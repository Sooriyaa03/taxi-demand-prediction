import { useState } from 'react'
import reactLogo from './assets/react.svg'
import viteLogo from '/vite.svg'
import './App.css'
import MapView from './mapView'

function App() {
  const [count, setCount] = useState(0)

  return (
    <>
      <h2 style={{ textAlign: "center" }}>My Leaflet Map</h2>
      <MapView />
    </>
  )
}

export default App
