"""
synth_engine.py —— 无需任何音源（soundfont）即可渲染一段器乐 demo。

纯 numpy/scipy 合成 + ffmpeg 导出。三种音色：
  - lead ：主旋律承载者（正弦波 + 泛音 + 轻微颤音）
  - pad  ：柔和的延音和弦
  - bass ：每小节的根音

用法（在其上写一段小脚本）：

    from synth_engine import export_song

    BPM = 70
    # 每个段落是一组小节；每个小节是 (和弦名, [(音符, 拍数), ...])
    # 音符示例：'C4'、'E4'、'A3'、'G4'；休止符用 'R'。拍数以四分音符为单位（4/4 拍）。
    verse = [
      ('C',   [('R',1),('E4',1),('E4',1),('D4',1)]),
      ('G/B', [('C4',2),('B3',1),('R',1)]),
      ('Am',  [('A3',1),('C4',1),('E4',1),('E4',1)]),
      ('Em',  [('D4',2),('B3',2)]),
      ...
    ]
    chorus = [ ... ]
    intro  = [('C',[('R',4)]),('Am',[('R',4)]),('F',[('R',4)]),('G',[('R',4)])]  # 仅和弦
    outro  = [('C',[('R',4)]),('C',[('R',4)])]

    export_song(
        sections={'intro':intro,'verse':verse,'chorus':chorus,'outro':outro},
        arrangement=['intro','verse','chorus','verse','chorus','outro'],
        bpm=BPM,
        out_path='/mnt/user-data/outputs/song_demo.mp3',
    )

已支持的和弦（按需扩展下方的 CHORDS/ROOT）：
  C, Am, Em, F, G, Dm, G/B  （可轻松添加三和弦）
"""
import numpy as np
import subprocess, os
from scipy.io import wavfile

SR = 44100  # 采样率

NOTE_IDX = {'C':0,'C#':1,'Db':1,'D':2,'D#':3,'Eb':3,'E':4,'F':5,'F#':6,
            'Gb':6,'G':7,'G#':8,'Ab':8,'A':9,'A#':10,'Bb':10,'B':11}

def freq(note):
    """'C4' -> 赫兹。'R'/None -> 0（休止符）。中央 C4 = 261.6 Hz。"""
    if note in (None, 'R', 'rest'):
        return 0.0
    name = note[:-1]; octv = int(note[-1])
    semis = NOTE_IDX[name] + (octv - 4) * 12 - 9   # 相对 A4=440 的半音数
    return 440.0 * (2 ** (semis / 12.0))

def _adsr(n, a, d, s, r, sus=0.7):
    """ADSR 包络：起音 a、衰减 d、（保持）、释放 r，sus 为延音电平。"""
    env = np.ones(n)
    an=min(int(a*SR),n); dn=min(int(d*SR),n-an); rn=min(int(r*SR),n)
    if an>0: env[:an]=np.linspace(0,1,an)
    if dn>0: env[an:an+dn]=np.linspace(1,sus,dn)
    env[an+dn:]=sus
    if rn>0: env[-rn:]=np.linspace(env[-rn] if n-rn>0 else sus,0,rn)
    return env

def lead(f, dur, amp=0.32):
    """主旋律音色：基频 + 2、3 次泛音 + 轻微颤音。"""
    n=int(dur*SR); t=np.arange(n)/SR
    if f==0: return np.zeros(n)
    vib=1+0.006*np.sin(2*np.pi*5.2*t)   # 轻微颤音
    ph=2*np.pi*f*np.cumsum(vib)/SR
    w=np.sin(ph)+0.28*np.sin(2*ph)+0.12*np.sin(3*ph)
    return amp*w*_adsr(n,0.02,0.12,0.75,min(0.18,dur*0.4),0.7)

def pad(f, dur, amp=0.10):
    """和弦铺底音色：柔和、缓起。"""
    n=int(dur*SR); t=np.arange(n)/SR
    if f==0: return np.zeros(n)
    w=np.sin(2*np.pi*f*t)+0.5*np.sin(2*np.pi*2*f*t)+0.25*np.sin(2*np.pi*3*f*t)
    return amp*w*_adsr(n,0.12,0.2,0.8,0.3,0.85)

def bass(f, dur, amp=0.22):
    """贝斯音色：根音，低泛音。"""
    n=int(dur*SR); t=np.arange(n)/SR
    if f==0: return np.zeros(n)
    w=np.sin(2*np.pi*f*t)+0.15*np.sin(2*np.pi*2*f*t)
    return amp*w*_adsr(n,0.01,0.1,0.7,0.1,0.6)

# 和弦 -> 三和弦音名（pad 用）
CHORDS = {
    'C':['C3','E3','G3'], 'Am':['A2','C3','E3'], 'Em':['E2','G2','B2'],
    'F':['F2','A2','C3'], 'G':['G2','B2','D3'], 'Dm':['D3','F3','A3'],
    'G/B':['B2','D3','G3'],
    # 按需添加，例如 'D':['D3','F#3','A3'], 'E':['E3','G#3','B3']
}
# 和弦 -> 根音（bass 用）
ROOT = {'C':'C2','Am':'A1','Em':'E2','F':'F2','G':'G2','Dm':'D2','G/B':'B1'}

def render_section(bars, bpm, lead_amp=0.32):
    """bars: [(和弦, [(音符,拍数),...]), ...] -> (旋律数组, 伴奏数组)。"""
    beat = 60.0/bpm   # 每拍秒数
    mel=[]; harm=[]
    for chord, notes in bars:
        bar_len=int(4*beat*SR)
        seg=np.zeros(0)
        for note, beats in notes:
            seg=np.concatenate([seg, lead(freq(note), beats*beat, lead_amp)])
        seg = np.concatenate([seg, np.zeros(bar_len-len(seg))]) if len(seg)<bar_len else seg[:bar_len]
        mel.append(seg)
        hb=np.zeros(bar_len)
        if chord in CHORDS:
            # 和弦在第 1、3 拍各铺一次（每次两拍）
            for nt in CHORDS[chord]:
                p=pad(freq(nt),2*beat); hb[:len(p)]+=p
                half=int(2*beat*SR); p2=pad(freq(nt),2*beat); hb[half:half+len(p2)]+=p2
            b=bass(freq(ROOT[chord]),4*beat); hb[:len(b)]+=b
        harm.append(hb[:bar_len])
    return np.concatenate(mel), np.concatenate(harm)

def reverb(x, taps=((0.03,0.25),(0.06,0.16),(0.10,0.10))):
    """简易混响：几路延时叠加。"""
    out=x.copy()
    for d,g in taps:
        dn=int(d*SR); out[dn:]+=g*x[:-dn]
    return out

def export_song(sections, arrangement, bpm, out_path,
                backing_gain=1.0, master_gain=0.92):
    """按 arrangement（段落名列表）渲染并导出 MP3。
    sections: 段落名 -> bars 的字典。arrangement: 有序的段落名列表（可重复）。"""
    mels=[]; hars=[]
    for name in arrangement:
        m,h = render_section(sections[name], bpm)
        mels.append(m); hars.append(h)
    mel=np.concatenate(mels); har=np.concatenate(hars)
    L=max(len(mel),len(har))
    mel=np.concatenate([mel,np.zeros(L-len(mel))])
    har=np.concatenate([har,np.zeros(L-len(har))])
    mix=mel + backing_gain*har
    mix=reverb(mix)
    mix/=(np.max(np.abs(mix))+1e-9); mix*=master_gain
    mix=np.tanh(mix*1.1)/np.tanh(1.1)   # 软限幅
    wav=out_path.rsplit('.',1)[0]+'.wav'
    wavfile.write(wav, SR, (mix*32767).astype(np.int16))
    subprocess.run(['ffmpeg','-y','-i',wav,'-codec:a','libmp3lame','-b:a','192k',
                    out_path,'-loglevel','error'], check=True)
    os.remove(wav)
    return {'duration_s': round(len(mix)/SR,1), 'path': out_path}
