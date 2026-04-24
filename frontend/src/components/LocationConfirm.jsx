const LocationConfirm = ({ location, onConfirm }) => {
  if (!location) return null;

  return (
    <div className="p-4 border rounded-xl bg-gray-50">
      <p className="mb-2">
        Detected location: <strong>{location}</strong>
      </p>

      <button
        onClick={onConfirm}
        className="bg-green-600 text-white px-4 py-2 rounded-xl"
      >
        Confirm
      </button>
    </div>
  );
};

export default LocationConfirm;