// From ../sylhet/tests/framing.ts
import { world } from './map'
import { frame, coverage } from '../src/render/framing'
import { point, dist } from '../src/world/map'
import { VIEW } from '../src/tuning'
const map = await world()
for (const id of [0, 1, 2, 4, 7, 8, 11, 12, 16, 18]) {
  const p = map.places[id],
    a = point(p.board),
    region = await map.region(a.x, a.z, 650, 'harvest')
  const path = region.lines
    .flatMap((l) => l.p.map(point))
    .filter((t) => dist(a, t) < 270 && !region.out(t.x, t.z) && region.edge(t.x, t.z) < -1)
  let sum = 0
  for (let i = 0; i < 300; i++) {
    const v = path[i % path.length] || a,
      mode = i % 2 ? 'foot' : 'van',
      h = i % 2 ? VIEW.walkM : VIEW.roadM
    const f = frame(region, mode, v, h, 16 / 9)
    sum += coverage(region, mode, v.x + f.x, v.z + f.z, h * f.height, 16 / 9, 20)
  }
  console.log(p.en, Math.round(sum / 3) + '% enterable')
  if (sum < 210) process.exitCode = 1
}
