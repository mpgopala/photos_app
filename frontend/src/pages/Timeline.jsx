import { useEffect, useState } from 'react';
import axios from 'axios';

const API_URL = 'http://localhost:8000';

export default function Timeline() {
    const [photos, setPhotos] = useState([]);

    useEffect(() => {
        fetchPhotos();
    }, []);

    const fetchPhotos = async () => {
        try {
            const res = await axios.get(`${API_URL}/photos`);
            setPhotos(res.data);
        } catch (err) {
            console.error(err);
        }
    };

    const triggerScan = async () => {
        try {
            await axios.post(`${API_URL}/scan`);
            fetchPhotos();
        } catch (err) {
            console.error(err);
        }
    }

    return (
        <div>
            <div className="flex justify-between items-center mb-8">
                <h2 className="text-3xl font-bold text-gray-900">Timeline</h2>
                <button onClick={triggerScan} className="bg-blue-600 text-white px-4 py-2 rounded-lg hover:bg-blue-700 transition-colors">
                    Scan Photos
                </button>
            </div>

            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4">
                {photos.map((photo) => (
                    <div key={photo.id} className="aspect-square rounded-lg overflow-hidden bg-gray-200 group relative">
                        <img
                            src={`${API_URL}/thumbnail/${photo.id}`}
                            alt="Photo"
                            className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                            loading="lazy"
                        />
                        <div className="absolute inset-0 bg-black/0 group-hover:bg-black/20 transition-colors" />
                    </div>
                ))}
            </div>
        </div>
    );
}
