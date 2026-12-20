// Node.js 18+. Render a local stereo effects stem, never modifying the source.
import fs from 'node:fs'
const [input, output] = process.argv.slice(2)
if (!input || !output?.endsWith('.wav')) throw Error('Uso: node sfx.mjs mapa.json salida.wav')
const { duration, cues } = JSON.parse(fs.readFileSync(input, 'utf8'))
const check = (ok, msg) => { if (!ok) throw Error(msg) }
const range = (n, lo, hi) => Number.isFinite(n) && n >= lo && n <= hi
check(range(duration, .1, 180) && Array.isArray(cues) && cues.length <= 500, 'Duración o lista de eventos inválida')
const rate = 48000, count = Math.round(duration * rate)
const stem = new Float32Array(2 * count)
const presets = {
  impact: [176, 43, .35, .26, 1], stamp: [248, 60, .21, .55, 1],
  swipe: [260, 820, .32, .88, 1], paper: [0, 0, .105, 1, 1],
  tap: [520, 126, .079, .3, 1], keys: [940, 230, .048, .56, 5],
  chime: [704, 704, .31, 0, 2], pulse: [225, 122, .165, .02, 1]
}
let seed = 81
function random(){
  seed = (Math.imul(1664525, seed) + 1013904223) >>> 0
  return seed / 4294967296
}
for (const event of cues) {
  const { at, fx, db = -19, pan = 0, pitch = 1, step = .075 } = event
  check(Object.hasOwn(presets, fx) && range(at, 0, duration) && at < duration, 'Efecto o tiempo inválido')
  const [start, end, length, noise, hits] = presets[fx]
  const repeat = event.count ?? hits
  check(range(db, -72, 0) && range(pan, -1, 1) && range(pitch, .25, 3) &&
        Number.isInteger(repeat) && range(repeat, 1, 16) && range(step, .01, 3), 'Parámetros de audio inválidos')
  const left = Math.sqrt((1-pan)/2), right = Math.sqrt((1+pan)/2)
  for (let n = 0; n < repeat; n++) {
    const offset = Math.round((at + n * step) * rate)
    check(offset < count, 'Evento después del final')
    const factor = pitch * (fx === 'chime' ? [1, 1.33, 2][n%3] : fx === 'keys' ? .8 + random()*.42 : 1)
    const frames = Math.round(length * rate)
    const gain = 10**(db/20)
    let phase = 0, low = 0
    for(let i=0;i<frames && offset+i<count;i++){
      const u = i/frames, freq = (end+(start-end)*(1-u)**(start>end ? 4 : 1))*factor
      phase += 2*Math.PI*freq/rate
      const hiss = random()*2-1
      low += .17*(hiss-low)
      const env = fx === 'swipe' ? Math.sin(Math.PI*u)**2 : Math.min(1,i/60)*Math.exp(-4*u)*(1-u)
      const wave = Math.sin(phase)+.18*Math.sin(2.01*phase)
      const grain = fx === 'swipe' ? 2*low : hiss-low
      const value = gain*env*((1-noise)*wave+noise*grain)
      const k = (offset+i)*2
      stem[k] += value*left
      stem[k+1] += value*right
    }
  }
}
const wav = Buffer.alloc(44 + count * 4)
wav.write('RIFF',0); wav.writeUInt32LE(wav.length-8,4); wav.write('WAVEfmt ',8)
wav.writeUInt32LE(16,16); wav.writeUInt16LE(1,20); wav.writeUInt16LE(2,22)
wav.writeUInt32LE(rate,24); wav.writeUInt32LE(rate*4,28)
wav.writeUInt16LE(4,32); wav.writeUInt16LE(16,34)
wav.write('data',36); wav.writeUInt32LE(count*4,40)
for(let i=0;i<stem.length;i++) {
  const edge = Math.min(1,(stem.length-i)/480)
  wav.writeInt16LE(Math.round(32767*Math.tanh(stem[i])*edge),44+i*2)
}
fs.writeFileSync(output, wav, {flag:'wx'})
console.log(duration+' s | 48 kHz stereo PCM | '+cues.length+' eventos')

