import { useEffect, useState } from 'react';

// “我的裝置”——列出使用者透過 Device Flow 授權過的裝置
export function DevicesPage() {
  const [devices, setDevices] = useState([]);
  useEffect(() => {
    fetch('/api/auth/device/sessions').then(r => r.json()).then(setDevices);
  }, []);
  return (
    <ul>{devices.map(d => <li key={d.client_id}>{d.client_id} · {d.approved_at}</li>)}</ul>
  );
}
