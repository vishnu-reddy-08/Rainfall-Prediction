/* ═══════════════════════════════════════════════════════════
   RainCast AI — Weather App JavaScript
   ═══════════════════════════════════════════════════════════ */

'use strict';

/* ── City Database ──────────────────────────────────────────────────────────── */
const CITIES = [
  // Australia
  { city:'Sydney',      country:'Australia', flag:'🇦🇺', lat:-33.87, lon:151.21,
    weather:{ MinTemp:12, MaxTemp:22, Rainfall:2.1, Evaporation:5.0, Sunshine:6.5,
              WindDir:'NE', WindSpeed:28, Humidity:72, Pressure:1014, Cloud:5, Temp:18, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Melbourne',   country:'Australia', flag:'🇦🇺', lat:-37.81, lon:144.96,
    weather:{ MinTemp:10, MaxTemp:19, Rainfall:1.2, Evaporation:3.5, Sunshine:4.0,
              WindDir:'SW', WindSpeed:30, Humidity:68, Pressure:1010, Cloud:6, Temp:15, RainToday:0 },
    icon:'🌥️', desc:'Mostly Cloudy', type:'cloudy' },
  { city:'Brisbane',    country:'Australia', flag:'🇦🇺', lat:-27.47, lon:153.02,
    weather:{ MinTemp:18, MaxTemp:28, Rainfall:0.0, Evaporation:6.2, Sunshine:9.0,
              WindDir:'SE', WindSpeed:20, Humidity:55, Pressure:1018, Cloud:2, Temp:25, RainToday:0 },
    icon:'☀️', desc:'Sunny', type:'clear' },
  { city:'Perth',       country:'Australia', flag:'🇦🇺', lat:-31.95, lon:115.86,
    weather:{ MinTemp:22, MaxTemp:35, Rainfall:0.0, Evaporation:9.2, Sunshine:12.0,
              WindDir:'E',  WindSpeed:15, Humidity:25, Pressure:1022, Cloud:1, Temp:32, RainToday:0 },
    icon:'🌞', desc:'Hot & Sunny', type:'clear' },
  { city:'Adelaide',    country:'Australia', flag:'🇦🇺', lat:-34.93, lon:138.60,
    weather:{ MinTemp:16, MaxTemp:26, Rainfall:0.0, Evaporation:7.0, Sunshine:10.0,
              WindDir:'NW', WindSpeed:22, Humidity:40, Pressure:1020, Cloud:2, Temp:24, RainToday:0 },
    icon:'☀️', desc:'Clear & Warm', type:'clear' },
  { city:'Darwin',      country:'Australia', flag:'🇦🇺', lat:-12.46, lon:130.84,
    weather:{ MinTemp:24, MaxTemp:33, Rainfall:8.4, Evaporation:5.0, Sunshine:5.0,
              WindDir:'NW', WindSpeed:35, Humidity:88, Pressure:1006, Cloud:7, Temp:30, RainToday:1 },
    icon:'🌧️', desc:'Heavy Rain', type:'rainy' },
  { city:'Hobart',      country:'Australia', flag:'🇦🇺', lat:-42.88, lon:147.32,
    weather:{ MinTemp:8,  MaxTemp:15, Rainfall:3.2, Evaporation:2.5, Sunshine:3.5,
              WindDir:'W',  WindSpeed:40, Humidity:78, Pressure:1008, Cloud:7, Temp:12, RainToday:1 },
    icon:'🌦️', desc:'Rain Showers', type:'rainy' },
  { city:'Canberra',    country:'Australia', flag:'🇦🇺', lat:-35.28, lon:149.13,
    weather:{ MinTemp:5,  MaxTemp:17, Rainfall:0.5, Evaporation:4.0, Sunshine:7.0,
              WindDir:'N',  WindSpeed:18, Humidity:50, Pressure:1016, Cloud:3, Temp:14, RainToday:0 },
    icon:'🌤️', desc:'Mostly Sunny', type:'clear' },

  // International
  { city:'Mumbai',      country:'India',     flag:'🇮🇳', lat:19.07, lon:72.87,
    weather:{ MinTemp:26, MaxTemp:34, Rainfall:12.0, Evaporation:4.5, Sunshine:4.0,
              WindDir:'SW', WindSpeed:40, Humidity:90, Pressure:1002, Cloud:8, Temp:32, RainToday:1 },
    icon:'🌧️', desc:'Monsoon Rain', type:'rainy' },
  { city:'Delhi',       country:'India',     flag:'🇮🇳', lat:28.61, lon:77.21,
    weather:{ MinTemp:28, MaxTemp:40, Rainfall:0.0, Evaporation:8.0, Sunshine:10.0,
              WindDir:'NW', WindSpeed:18, Humidity:35, Pressure:1000, Cloud:2, Temp:38, RainToday:0 },
    icon:'☀️', desc:'Hot & Sunny', type:'clear' },
  { city:'Bangalore',   country:'India',     flag:'🇮🇳', lat:12.97, lon:77.59,
    weather:{ MinTemp:18, MaxTemp:26, Rainfall:2.5, Evaporation:4.0, Sunshine:6.0,
              WindDir:'SE', WindSpeed:15, Humidity:65, Pressure:1012, Cloud:4, Temp:23, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Chennai',     country:'India',     flag:'🇮🇳', lat:13.08, lon:80.27,
    weather:{ MinTemp:26, MaxTemp:34, Rainfall:4.0, Evaporation:6.0, Sunshine:5.5,
              WindDir:'NE', WindSpeed:25, Humidity:78, Pressure:1008, Cloud:6, Temp:31, RainToday:1 },
    icon:'🌦️', desc:'Humid & Cloudy', type:'cloudy' },
  { city:'Kolkata',     country:'India',     flag:'🇮🇳', lat:22.57, lon:88.36,
    weather:{ MinTemp:24, MaxTemp:32, Rainfall:6.0, Evaporation:5.5, Sunshine:4.5,
              WindDir:'SE', WindSpeed:30, Humidity:85, Pressure:1005, Cloud:7, Temp:30, RainToday:1 },
    icon:'🌧️', desc:'Rainy', type:'rainy' },
  { city:'Hyderabad',   country:'India',     flag:'🇮🇳', lat:17.38, lon:78.47,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0,
              WindDir:'S',  WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'New York',    country:'USA',       flag:'🇺🇸', lat:40.71, lon:-74.00,
    weather:{ MinTemp:12, MaxTemp:20, Rainfall:0.0, Evaporation:4.5, Sunshine:6.0,
              WindDir:'SW', WindSpeed:30, Humidity:65, Pressure:1012, Cloud:6, Temp:18, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Los Angeles', country:'USA',       flag:'🇺🇸', lat:34.05, lon:-118.24,
    weather:{ MinTemp:18, MaxTemp:28, Rainfall:0.0, Evaporation:7.0, Sunshine:11.0,
              WindDir:'W',  WindSpeed:16, Humidity:45, Pressure:1017, Cloud:1, Temp:25, RainToday:0 },
    icon:'☀️', desc:'Sunny', type:'clear' },
  { city:'Chicago',     country:'USA',       flag:'🇺🇸', lat:41.88, lon:-87.63,
    weather:{ MinTemp:8,  MaxTemp:17, Rainfall:1.5, Evaporation:3.5, Sunshine:5.0,
              WindDir:'N',  WindSpeed:45, Humidity:70, Pressure:1009, Cloud:6, Temp:13, RainToday:0 },
    icon:'🌥️', desc:'Windy & Cloudy', type:'cloudy' },
  { city:'London',      country:'UK',        flag:'🇬🇧', lat:51.51, lon:-0.12,
    weather:{ MinTemp:10, MaxTemp:16, Rainfall:2.8, Evaporation:2.0, Sunshine:3.5,
              WindDir:'SW', WindSpeed:32, Humidity:80, Pressure:1007, Cloud:7, Temp:14, RainToday:1 },
    icon:'🌦️', desc:'Light Rain', type:'rainy' },
  { city:'Tokyo',       country:'Japan',     flag:'🇯🇵', lat:35.68, lon:139.69,
    weather:{ MinTemp:18, MaxTemp:26, Rainfall:3.5, Evaporation:4.0, Sunshine:5.0,
              WindDir:'SE', WindSpeed:20, Humidity:72, Pressure:1010, Cloud:5, Temp:23, RainToday:0 },
    icon:'🌥️', desc:'Mostly Cloudy', type:'cloudy' },
  { city:'Singapore',   country:'Singapore', flag:'🇸🇬', lat:1.35, lon:103.82,
    weather:{ MinTemp:25, MaxTemp:32, Rainfall:9.0, Evaporation:5.0, Sunshine:5.0,
              WindDir:'SW', WindSpeed:18, Humidity:88, Pressure:1008, Cloud:7, Temp:30, RainToday:1 },
    icon:'🌧️', desc:'Tropical Rain', type:'rainy' },
  { city:'Dubai',       country:'UAE',       flag:'🇦🇪', lat:25.20, lon:55.27,
    weather:{ MinTemp:28, MaxTemp:40, Rainfall:0.0, Evaporation:10.0, Sunshine:13.0,
              WindDir:'NW', WindSpeed:20, Humidity:40, Pressure:1003, Cloud:0, Temp:38, RainToday:0 },
    icon:'🌞', desc:'Hot & Clear', type:'clear' },
  { city:'Paris',       country:'France',    flag:'🇫🇷', lat:48.85, lon:2.35,
    weather:{ MinTemp:12, MaxTemp:20, Rainfall:1.5, Evaporation:2.5, Sunshine:5.5,
              WindDir:'W',  WindSpeed:24, Humidity:68, Pressure:1012, Cloud:4, Temp:17, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Berlin',      country:'Germany',   flag:'🇩🇪', lat:52.52, lon:13.40,
    weather:{ MinTemp:8,  MaxTemp:16, Rainfall:2.0, Evaporation:2.0, Sunshine:4.5,
              WindDir:'W',  WindSpeed:22, Humidity:72, Pressure:1010, Cloud:6, Temp:13, RainToday:0 },
    icon:'🌥️', desc:'Overcast', type:'cloudy' },
  { city:'Toronto',     country:'Canada',    flag:'🇨🇦', lat:43.65, lon:-79.38,
    weather:{ MinTemp:6,  MaxTemp:15, Rainfall:1.0, Evaporation:3.0, Sunshine:5.5,
              WindDir:'NW', WindSpeed:25, Humidity:62, Pressure:1015, Cloud:4, Temp:12, RainToday:0 },
    icon:'⛅', desc:'Partly Sunny', type:'clear' },
  { city:'Adilabad', country:'India', flag:'🇮🇳', lat:19.68, lon:78.53,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Bhadradri Kothagudem', country:'India', flag:'🇮🇳', lat:17.53, lon:80.61,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Hanumakonda', country:'India', flag:'🇮🇳', lat:18.01, lon:79.56,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Jagtial', country:'India', flag:'🇮🇳', lat:18.80, lon:78.91,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Jangaon', country:'India', flag:'🇮🇳', lat:17.72, lon:79.16,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Jayashankar Bhupalpally', country:'India', flag:'🇮🇳', lat:18.43, lon:79.86,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Jogulamba Gadwal', country:'India', flag:'🇮🇳', lat:16.28, lon:77.80,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Kamareddy', country:'India', flag:'🇮🇳', lat:18.32, lon:78.34,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Karimnagar', country:'India', flag:'🇮🇳', lat:18.44, lon:79.13,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Khammam', country:'India', flag:'🇮🇳', lat:17.25, lon:80.15,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Komaram Bheem Asifabad', country:'India', flag:'🇮🇳', lat:19.36, lon:79.29,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Mahabubabad', country:'India', flag:'🇮🇳', lat:17.60, lon:80.01,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Mahabubnagar', country:'India', flag:'🇮🇳', lat:16.74, lon:77.99,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Mancherial', country:'India', flag:'🇮🇳', lat:18.87, lon:79.44,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Medak', country:'India', flag:'🇮🇳', lat:18.05, lon:78.26,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Medchal-Malkajgiri', country:'India', flag:'🇮🇳', lat:17.57, lon:78.51,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Mulugu', country:'India', flag:'🇮🇳', lat:18.19, lon:79.94,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Nagarkurnool', country:'India', flag:'🇮🇳', lat:16.49, lon:78.57,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Nalgonda', country:'India', flag:'🇮🇳', lat:17.06, lon:79.27,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Narayanpet', country:'India', flag:'🇮🇳', lat:16.74, lon:77.50,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Nirmal', country:'India', flag:'🇮🇳', lat:19.10, lon:78.34,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Nizamabad', country:'India', flag:'🇮🇳', lat:18.67, lon:78.09,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Peddapalli', country:'India', flag:'🇮🇳', lat:18.62, lon:79.38,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Rajanna Sircilla', country:'India', flag:'🇮🇳', lat:18.39, lon:78.84,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Ranga Reddy', country:'India', flag:'🇮🇳', lat:17.20, lon:78.29,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Sangareddy', country:'India', flag:'🇮🇳', lat:17.61, lon:78.08,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Siddipet', country:'India', flag:'🇮🇳', lat:18.10, lon:78.85,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Suryapet', country:'India', flag:'🇮🇳', lat:17.14, lon:79.62,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Vikarabad', country:'India', flag:'🇮🇳', lat:17.34, lon:77.90,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Wanaparthy', country:'India', flag:'🇮🇳', lat:16.36, lon:78.06,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Warangal', country:'India', flag:'🇮🇳', lat:17.97, lon:79.59,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
  { city:'Yadadri Bhuvanagiri', country:'India', flag:'🇮🇳', lat:17.51, lon:78.90,
    weather:{ MinTemp:22, MaxTemp:32, Rainfall:1.0, Evaporation:5.0, Sunshine:7.0, WindDir:'S', WindSpeed:20, Humidity:60, Pressure:1010, Cloud:3, Temp:29, RainToday:0 },
    icon:'⛅', desc:'Partly Cloudy', type:'cloudy' },
];

const QUICK_CITIES = ['Sydney','New York','Mumbai','London','Tokyo','Dubai','Bangalore'];

/* ── State ─────────────────────────────────────────────────────────────────── */
let currentCity = null;
let currentWeather = null;

/* ── DOM Refs ───────────────────────────────────────────────────────────────── */
const citySearch     = document.getElementById('citySearch');
const searchClear    = document.getElementById('searchClear');
const searchDropdown = document.getElementById('searchDropdown');
const bgLayer        = document.getElementById('bgLayer');
const particles      = document.getElementById('particles');
const cloudLayer     = document.getElementById('cloudLayer');

/* ── Init ───────────────────────────────────────────────────────────────────── */
document.addEventListener('DOMContentLoaded', () => {
  buildQuickPills();
  loadModelMetrics();
  setupSearch();
  setupInfoModal();
  setupAccordion();
  setupAdjustForm();
  updateClock();
  setInterval(updateClock, 30000);
  // Auto-load Sydney on start
  setTimeout(() => selectCity(CITIES.find(c => c.city === 'Sydney')), 300);
});

/* ── Clock ──────────────────────────────────────────────────────────────────── */
function updateClock() {
  const el = document.getElementById('wcTime');
  if (!el) return;
  const now = new Date();
  el.textContent = now.toLocaleString('en-US', {
    weekday:'short', month:'short', day:'numeric',
    hour:'2-digit', minute:'2-digit', hour12:true
  });
}

/* ── Quick Pills ────────────────────────────────────────────────────────────── */
function buildQuickPills() {
  const container = document.getElementById('quickPills');
  QUICK_CITIES.forEach(name => {
    const cityData = CITIES.find(c => c.city === name);
    if (!cityData) return;
    const pill = document.createElement('button');
    pill.className = 'qc-pill';
    pill.dataset.city = name;
    pill.textContent = `${cityData.flag} ${name}`;
    pill.addEventListener('click', () => selectCity(cityData));
    container.appendChild(pill);
  });
}

/* ── Search ─────────────────────────────────────────────────────────────────── */
function setupSearch() {
  citySearch.addEventListener('input', () => {
    const q = citySearch.value.trim().toLowerCase();
    searchClear.style.display = q ? 'flex' : 'none';

    if (q.length < 1) { searchDropdown.classList.remove('open'); return; }

    const matches = CITIES.filter(c =>
      c.city.toLowerCase().includes(q) || c.country.toLowerCase().includes(q)
    ).slice(0, 8);

    if (!matches.length) {
      searchDropdown.innerHTML = `<div class="dropdown-item"><div class="di-info"><div class="di-city" style="color:var(--muted)">No results found</div></div></div>`;
    } else {
      searchDropdown.innerHTML = matches.map(c => `
        <div class="dropdown-item" data-city="${c.city}">
          <div class="di-flag">${c.flag}</div>
          <div class="di-info">
            <div class="di-city">${c.city}</div>
            <div class="di-country">${c.country}</div>
          </div>
          <div class="di-weather">${c.icon}</div>
        </div>
      `).join('');

      searchDropdown.querySelectorAll('.dropdown-item[data-city]').forEach(item => {
        item.addEventListener('click', () => {
          const cityData = CITIES.find(c => c.city === item.dataset.city);
          if (cityData) { selectCity(cityData); citySearch.blur(); }
        });
      });
    }
    searchDropdown.classList.add('open');
  });

  searchClear.addEventListener('click', () => {
    citySearch.value = '';
    searchClear.style.display = 'none';
    searchDropdown.classList.remove('open');
    citySearch.focus();
  });

  document.addEventListener('click', e => {
    if (!e.target.closest('.search-section')) {
      searchDropdown.classList.remove('open');
    }
  });

  citySearch.addEventListener('keydown', e => {
    if (e.key === 'Escape') { searchDropdown.classList.remove('open'); }
  });
}

/* ── Select City ────────────────────────────────────────────────────────────── */
async function selectCity(cityData) {
  if (!cityData) return;
  currentCity    = cityData;

  // Close search
  searchDropdown.classList.remove('open');
  citySearch.value = '';
  searchClear.style.display = 'none';

  // Update quick pills
  document.querySelectorAll('.qc-pill').forEach(p => {
    p.classList.toggle('active', p.dataset.city === cityData.city);
  });

  // Show loading
  showPredLoading();

  try {
    // Fetch live weather from our backend (which queries OpenWeather)
    const res = await fetch(`/api/weather/${encodeURIComponent(cityData.city)}`);
    if (!res.ok) {
      throw new Error(`Failed to fetch live weather: ${res.statusText}`);
    }
    const live = await res.json();

    // Map live weather parameters to predictRain interface
    currentWeather = {
      MinTemp:     live.min_temp,
      MaxTemp:     live.max_temp,
      Rainfall:    live.rainfall_mm,
      Evaporation: live.evaporation,
      Sunshine:    live.sunshine_hrs,
      WindDir:     live.wind_dir,
      WindSpeed:   live.wind_speed,
      Humidity:    live.humidity,
      Pressure:    live.pressure,
      Cloud:       live.cloud_okta,
      Temp:        live.temp,
      RainToday:   live.rain_today
    };

    const updatedCityData = {
      ...cityData,
      icon: live.weather_icon,
      desc: live.weather_desc,
      type: live.weather_type,
      weather: currentWeather
    };

    // Update background & card with live data
    updateBackground(updatedCityData.type);
    updateWeatherCard(updatedCityData);

    // Fill adjustment form
    fillAdjustForm(currentWeather, cityData.city);

    // Predict rain using live weather
    await predictRain(updatedCityData);

  } catch (err) {
    console.warn("Using mock weather fallback due to error:", err);
    // Fallback to pre-configured static weather
    currentWeather = { ...cityData.weather };
    updateBackground(cityData.type);
    updateWeatherCard(cityData);
    fillAdjustForm(cityData.weather, cityData.city);
    await predictRain(cityData);
  }

  // Show detail card
  document.getElementById('detailCard').style.display = 'block';
}

/* ── Background ─────────────────────────────────────────────────────────────── */
function updateBackground(type) {
  document.body.className = `weather-${type}`;

  // Clear particles
  particles.innerHTML = '';
  cloudLayer.innerHTML = '';

  if (type === 'rainy' || type === 'stormy') {
    // Rain drops
    const count = type === 'stormy' ? 100 : 65;
    for (let i = 0; i < count; i++) {
      const drop = document.createElement('div');
      drop.className = 'raindrop-particle';
      const h    = Math.random() * 100 + 40;
      const left = Math.random() * 110 - 5;
      const dur  = Math.random() * 0.6 + 0.6;
      const del  = Math.random() * 3;
      const op   = Math.random() * 0.5 + 0.3;
      drop.style.cssText = `left:${left}%;height:${h}px;opacity:${op};animation-duration:${dur}s;animation-delay:${del}s;`;
      particles.appendChild(drop);
    }
  }

  // Add clouds
  const cloudCount = type === 'clear' ? 1 : type === 'cloudy' ? 3 : 5;
  for (let i = 0; i < cloudCount; i++) {
    const cloud = document.createElement('div');
    cloud.className = 'cloud';
    const w    = Math.random() * 200 + 120;
    const h    = w * 0.4;
    const top  = Math.random() * 30 + 2;
    const dur  = Math.random() * 60 + 80;
    const del  = Math.random() * -80;
    const op   = type === 'clear' ? 0.06 : 0.12;
    cloud.style.cssText = `width:${w}px;height:${h}px;top:${top}%;opacity:${op};animation-duration:${dur}s;animation-delay:${del}s;`;
    cloudLayer.appendChild(cloud);
  }
}

/* ── Weather Card ───────────────────────────────────────────────────────────── */
function updateWeatherCard(cityData) {
  const w = cityData.weather;

  // Location
  document.getElementById('wcCity').textContent    = cityData.city;
  document.getElementById('wcCountry').textContent = `${cityData.flag} ${cityData.country}`;

  // Icon & temp
  document.getElementById('wcWeatherIcon').textContent = cityData.icon;
  document.getElementById('wcTemp').textContent        = `${w.Temp}°`;
  document.getElementById('wcFeels').textContent       = `${(w.Temp - 2).toFixed(1)}°C`;
  document.getElementById('wcDesc').textContent        = cityData.desc;

  // Stats
  document.getElementById('wcHumidity').textContent = `${w.Humidity}%`;
  document.getElementById('wcWind').textContent      = `${w.WindSpeed} km/h`;
  document.getElementById('wcPressure').textContent  = `${w.Pressure} hPa`;
  document.getElementById('wcCloud').textContent     = `${w.Cloud}/8`;

  // Rainfall bar (max scale: 30mm)
  const pct = Math.min(w.Rainfall / 30 * 100, 100);
  document.getElementById('wcRainFill').style.width = `${pct}%`;
  document.getElementById('wcRainVal').textContent  = `${w.Rainfall} mm`;

  // Animate card in
  const card = document.getElementById('weatherCard');
  card.classList.remove('fade-in');
  void card.offsetWidth;
  card.classList.add('fade-in');
}

/* ── Prediction Flow ────────────────────────────────────────────────────────── */
function showPredLoading() {
  document.getElementById('predIdle').style.display    = 'none';
  document.getElementById('predResult').style.display  = 'none';
  document.getElementById('predLoading').style.display = 'flex';
}

async function predictRain(cityData, overrides = {}) {
  const weather = { ...cityData.weather, ...overrides };

  const payload = {
    Location:    cityData.city,
    MinTemp:     weather.MinTemp,
    MaxTemp:     weather.MaxTemp,
    Rainfall:    weather.Rainfall,
    Evaporation: weather.Evaporation,
    Sunshine:    weather.Sunshine,
    WindDir:     weather.WindDir,
    WindSpeed:   weather.WindSpeed,
    Humidity:    weather.Humidity,
    Pressure:    weather.Pressure,
    Cloud:       weather.Cloud,
    Temp:        weather.Temp,
    RainToday:   weather.RainToday,
    threshold:   parseFloat(document.getElementById('adj_Threshold')?.value || '0.50'),
  };

  try {
    const res = await fetch('/api/predict', {
      method:  'POST',
      headers: { 'Content-Type': 'application/json' },
      body:    JSON.stringify(payload),
    });

    if (!res.ok) {
      const err = await res.json();
      throw new Error(err.detail || `HTTP ${res.status}`);
    }

    const data = await res.json();
    showPredResult(data, cityData);
  } catch (err) {
    document.getElementById('predLoading').style.display = 'none';
    document.getElementById('predIdle').style.display    = 'block';
    showToast('❌ Prediction failed: ' + err.message, true);
  }
}

function showPredResult(data, cityData) {
  document.getElementById('predLoading').style.display = 'none';
  document.getElementById('predIdle').style.display    = 'none';

  const result  = document.getElementById('predResult');
  result.style.display = 'block';

  const isRain = data.prediction === 1;
  const pct    = Math.round(data.probability * 100);

  // Icon + Label
  document.getElementById('predResultIcon').textContent  = isRain ? '🌧️' : '☀️';
  const lbl = document.getElementById('predResultLabel');
  lbl.textContent = isRain ? 'Rain Tomorrow' : 'Clear Tomorrow';
  lbl.className   = `pred-result-label ${isRain ? 'rain' : 'clear'}`;

  // Gauge — arc length is 251px (semi-circle)
  const arc     = 251;
  const offset  = arc * (1 - data.probability);
  const gauge   = document.getElementById('gaugeFill');
  gauge.style.strokeDashoffset = offset;
  gauge.style.stroke = isRain
    ? 'url(#gaugeGrad)'
    : '#fbbf24';

  document.getElementById('gaugePct').textContent = `${pct}%`;

  // Update gradient based on rain/sun
  const grad = document.getElementById('gaugeGrad');
  if (grad) {
    if (isRain) {
      grad.children[0].setAttribute('stop-color', '#22d3ee');
      grad.children[1].setAttribute('stop-color', '#3b82f6');
    } else {
      grad.children[0].setAttribute('stop-color', '#fde68a');
      grad.children[1].setAttribute('stop-color', '#f59e0b');
    }
  }

  // Detail pills
  document.getElementById('predDetailPills').innerHTML = [
    `📍 ${data.location}`,
    `💦 ${cityData?.weather?.Humidity || '—'}% Humidity`,
    `🔵 ${cityData?.weather?.Pressure || '—'} hPa`,
    `☁️ Cloud ${cityData?.weather?.Cloud || '—'}/8`,
    `🎯 Threshold: ${data.threshold_used}`,
  ].map(t => `<span class="dp-pill">${t}</span>`).join('');

  // Animate in
  result.classList.remove('fade-in');
  void result.offsetWidth;
  result.classList.add('fade-in');

  showToast(isRain ? `🌧️ Rain expected in ${data.location} tomorrow!` : `☀️ Clear skies in ${data.location} tomorrow!`);
}

/* ── Adjust Form ────────────────────────────────────────────────────────────── */
function fillAdjustForm(weather, city) {
  const fields = ['MinTemp','MaxTemp','Rainfall','Evaporation','Sunshine',
                  'WindDir','WindSpeed','Humidity','Pressure','Cloud','Temp','RainToday'];
  fields.forEach(f => {
    const el = document.getElementById(`adj_${f}`);
    if (el) el.value = weather[f];
  });

  // Location hidden (use currentCity)
  const locationInput = document.getElementById('adj_Location');
  if (locationInput) locationInput.value = city;
}

function setupAdjustForm() {
  document.getElementById('adjustForm')?.addEventListener('submit', async e => {
    e.preventDefault();
    if (!currentCity) return;

    const overrides = {
      MinTemp:     +document.getElementById('adj_MinTemp').value,
      MaxTemp:     +document.getElementById('adj_MaxTemp').value,
      Rainfall:    +document.getElementById('adj_Rainfall').value,
      Evaporation: +document.getElementById('adj_Evaporation').value,
      Sunshine:    +document.getElementById('adj_Sunshine').value,
      WindDir:      document.getElementById('adj_WindDir').value,
      WindSpeed:   +document.getElementById('adj_WindSpeed').value,
      Humidity:    +document.getElementById('adj_Humidity').value,
      Pressure:    +document.getElementById('adj_Pressure').value,
      Cloud:       +document.getElementById('adj_Cloud').value,
      Temp:        +document.getElementById('adj_Temp').value,
      RainToday:   +document.getElementById('adj_RainToday').value,
    };

    const btn = document.getElementById('recalcBtn');
    btn.textContent = '⏳ Calculating…';
    btn.disabled = true;

    showPredLoading();
    await predictRain(currentCity, overrides);

    btn.textContent = '🔄 Re-calculate Prediction';
    btn.disabled = false;
  });
}

/* ── Accordion ──────────────────────────────────────────────────────────────── */
function setupAccordion() {
  const toggle = document.getElementById('detailToggle');
  const body   = document.getElementById('detailBody');
  const arrow  = document.getElementById('detailArrow');

  toggle?.addEventListener('click', () => {
    const isOpen = body.style.display !== 'none';
    body.style.display = isOpen ? 'none' : 'block';
    arrow.classList.toggle('open', !isOpen);
  });
}

/* ── Info Modal ─────────────────────────────────────────────────────────────── */
function setupInfoModal() {
  const modal  = document.getElementById('infoModal');
  const toggle = document.getElementById('infoToggle');
  toggle?.addEventListener('click', () => {
    modal.style.display = modal.style.display === 'none' ? 'flex' : 'none';
  });
  modal?.addEventListener('click', e => {
    if (e.target === modal) modal.style.display = 'none';
  });
  document.addEventListener('keydown', e => {
    if (e.key === 'Escape' && modal.style.display !== 'none') {
      modal.style.display = 'none';
    }
  });
}

/* ── Model Metrics ──────────────────────────────────────────────────────────── */
async function loadModelMetrics() {
  try {
    const res  = await fetch('/api/metrics');
    const data = await res.json();

    // metrics.json uses: test_accuracy, auc_roc, best_cv_accuracy, n_features
    function fmt(v) {
      if (v == null) return '—';
      return (v <= 1 ? (v * 100).toFixed(1) : v.toFixed(1)) + '%';
    }

    const set = (id, val) => { const el = document.getElementById(id); if (el) el.textContent = val; };
    set('mc_acc',  fmt(data.test_accuracy  ?? data.accuracy));
    set('mc_auc',  fmt(data.auc_roc        ?? data.roc_auc));
    set('mc_f1',   fmt(data.best_cv_accuracy ?? data.f1));
    set('mc_prec', data.n_features != null ? `${data.n_features} feat` : fmt(data.precision));

    // Update labels to match what we're actually showing
    const labels = document.querySelectorAll('.mc-lbl');
    if (labels[2]) labels[2].textContent = 'Best CV Acc';
    if (labels[3]) labels[3].textContent = 'Features';
  } catch (err) {
    console.warn('Could not load metrics:', err);
  }
}

/* ── Toast ──────────────────────────────────────────────────────────────────── */
function showToast(msg, isError = false) {
  const container = document.getElementById('toastContainer');
  const t = document.createElement('div');
  t.className = 'toast' + (isError ? ' error' : '');
  t.textContent = msg;
  container.appendChild(t);
  setTimeout(() => t.remove(), 3200);
}
