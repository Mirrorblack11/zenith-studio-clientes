"""Instrumental original de referencia: dos climas de house, sintetizados localmente."""
import argparse
import wave
import numpy as np

R = 48000
TAU = 2 * np.pi


def render(length, bpm, lift, root, seed):
    rng = np.random.default_rng(seed)
    size = round(length * R)
    t0 = np.arange(size) / R
    beat = 60 / bpm
    drums, band = [np.zeros((size, 2)) for _ in range(2)]

    def put(dst, at, x, gain, pan=0.0):
        i = round(at * R)
        if i < 0 or i >= size:
            return
        x = x[:size-i]
        dst[i:i+len(x)] += (x * gain)[:, None] * np.sqrt([1-pan,1+pan])

    def grain(seconds):
        return np.arange(round(seconds * R)) / R

    def env(t, attack, decay):
        return np.minimum(t / attack, 1) * np.exp(-t/decay) * np.clip((t[-1]-t)*45,0,1)

    def hz(midi):
        return 440 * 2 ** ((midi-69)/12)

    def drums_at(k):
        at = k * beat
        pos = k % 4
        t = grain(.32)
        kick = np.sin(TAU*(51*t + 2.3*(1-np.exp(-57*t))))*env(t,.001,.085)
        kick += rng.normal(size=len(t))*.10*np.exp(-t/.004)
        if lift or k not in (2,7):
            put(drums, at, np.tanh(1.75*kick), .69)
        if pos in (1,3):
            t = grain(.18)
            n = rng.normal(size=len(t))
            x = np.diff(n,prepend=0)*.25+.28*n
            hits = sum(np.exp(-np.maximum(t-delay,0)/tau)*(t>=delay)
                       for delay,tau in [(0,.003),(.009,.003),(.016,.004),(.023,.036)])
            put(drums,at+.008,x*hits+.26*np.sin(194*TAU*t)*env(t,.001,.036),.38)
        for j in (0,1,2,3):
            if j==1 and (not lift or pos%2==0):
                continue
            t = grain(.11 if j==2 else .052)
            x = rng.normal(size=len(t))
            x = np.diff(x,prepend=0)
            gain = [.018,.019,.048,.022][j] * rng.uniform(.8,1.1)
            put(drums, at+(j*.25+.037*(j%2))*beat, x*env(t,.001,.028 if j==2 else .013),
                gain, -.33 if j%2 else .29)
        if pos in (0,2) and lift:
            t = grain(.09)
            put(drums,at+beat*.768,np.sin(TAU*630*t+np.sin(920*t))*env(t,.001,.014),.099,-.41)

    def bass(at,note,duration,level):
        t = grain(duration)
        phase = TAU*hz(note)*t + .11*(1-np.exp(-80*t))
        sub = np.sin(phase)+.51*np.sin(2*phase)+.21*np.sin(3*phase)+.14*np.sin(4*phase)
        put(band,at,np.tanh(sub*1.7)*env(t,.006,.21),level)

    def keys(at,notes,duration,level):
        for i,note in enumerate(notes):
            t = grain(duration)
            ph = TAU*hz(note)*t
            tine = np.sin(ph+1.25*np.exp(-t/.085)*np.sin(2*ph))
            tine += .43*np.sin(1.003*ph)+.21*np.sin(2.003*ph)
            put(band,at+.006*i,tine*env(t,.006,duration*.38),level,(-1)**i*.48)

    # Bass notes and open chord voicings. The CTA lands on the tonic.
    changes = [(0,[15,19,22,26]),(-2,[14,17,21,24]),(-4,[12,15,19,22]),(-5,[11,14,17,21])]
    if lift:
        changes = [(-4,[12,15,19,22]),(-2,[14,17,21,24]),(0,[15,19,22,26]),
                   (3,[15,19,22,29]),(-4,[12,15,19,22]),(0,[15,19,22,26])]
    for k in range(int(np.ceil(length/beat))):
        if lift and k>=20 and length/beat<=23:
            break
        drums_at(k)
        note,chord = changes[(k//4)%len(changes)]
        base = root + note
        pos = k%4
        if pos==0:
            bass(k*beat, base, .7*beat, .4)
            keys(k*beat,[root+n for n in chord],1.46*beat,.079)
        if pos==2:
            bass(k*beat,base+7,.37*beat,.3)
        if pos!=0 or lift:
            bass((k+.516)*beat,base+(12 if pos==1 else 0),.38*beat,.34 if pos else .25)
        if pos in (1,3) or (lift and pos==2):
            keys((k+.5)*beat,[root+n for n in chord],.37*beat,.082)
        if pos==3:
            bass((k+.806)*beat,base+10,.17*beat,.21)
        if lift and k in (2,6,10,14,18):
            keys((k+.28)*beat,[root+chord[1]+12],.65*beat,.076)
    if lift and 20 < length/beat <= 23:
        bass(20*beat,root,1.0,.47)
        keys(20*beat,[root+i for i in (7,15,19,22,26)],1.38,.12)
    pump = 1-.69*np.exp(-np.remainder(t0,beat)/.08)
    mix = drums+band*pump[:,None]
    # Short stereo room, with the low end kept in the center.
    for delay,level in [(.047,.14),(.103,.089),(.169,.068),(.276,.044)]:
        i = round(delay*R)
        mix[i:] += level*band[:-i,::-1]
    mix *= np.minimum(1,(length-t0)/(.29 if lift else .10))[:,None]
    return .87 * np.tanh(1.13*mix)


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('file')
    ap.add_argument('--seconds',type=float,required=True)
    ap.add_argument('--bpm',type=float,required=True)
    ap.add_argument('--lift',action='store_true')
    ap.add_argument('--root',type=int,default=38,help='Nota MIDI de bajo, 38 = Re')
    ap.add_argument('--seed',type=int,default=73)
    a = ap.parse_args()
    if not (1<=a.seconds<=60 and 70<=a.bpm<=170 and 33<=a.root<=45 and a.file.endswith('.wav')):
        ap.error('Usá 1–60 segundos, 70–170 BPM, raíz MIDI 33–45 y una ruta .wav')
    x = render(a.seconds,a.bpm,a.lift,a.root,a.seed)
    with open(a.file,'xb') as f, wave.open(f,'wb') as out:
        out.setparams((2,2,R,len(x),'NONE','not compressed'))
        out.writeframes(np.rint(x*32767).astype('<i2').tobytes())

