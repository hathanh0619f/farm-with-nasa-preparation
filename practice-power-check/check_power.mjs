// Verify Node.js fetch to NASA POWER API works identically to browser runtime.
const url =
  'https://power.larc.nasa.gov/api/temporal/climatology/point?parameters=T2M&community=AG&longitude=105.78&latitude=10.03&format=JSON';

const res = await fetch(url);
if (!res.ok) {
  throw new Error(`HTTP ${res.status}`);
}
const json = await res.json();
console.log('[OK] Node fetch NASA POWER T2M JAN =', json.properties.parameter.T2M.JAN);
