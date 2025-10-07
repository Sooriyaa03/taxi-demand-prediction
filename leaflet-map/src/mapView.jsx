import { MapContainer, TileLayer, Marker, Popup } from 'react-leaflet';

const MapView = () => {
  const position = [13.0827, 80.2707]; // Chennai

  return (
    <div style={{ height: "100vh", width: "100%" }}>
      <MapContainer center={position} zoom={13} style={{ height: "100%", width: "100%" }}>
        <TileLayer
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
          attribution='© OpenStreetMap contributors'
        />
        <Marker position={position}>
          <Popup>Hello from Chennai!</Popup>
        </Marker>
      </MapContainer>
    </div>
  );
};

export default MapView;
