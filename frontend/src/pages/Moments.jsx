import { useEffect, useState } from 'react';
import axios from 'axios';

const API_URL = 'http://localhost:8000';

export default function Moments() {
    const [photos, setPhotos] = useState([]);

    useEffect(() => {
        fetchMoments();
    }, []);

    const fetchMoments = async () => {
        try {
            const res = await axios.get(`${API_URL}/moments`);
            setPhotos(res.data);
        } catch (err) {
            console.error(err);
        }
    };

    return (
        <div>
            <h2 className="text-3xl font-bold text-gray-900 mb-2">Moments</h2>
            <p className="text-gray-500 mb-8">Photos from this day in history</p>

            {photos.length === 0 ? (
                <div className="text-center py-20 text-gray-500">
                    No moments found for today.
                </div>
            ) : (
                <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4">
                    {photos.map((photo) => (
                        <div key={photo.id} className="aspect-square rounded-lg overflow-hidden bg-gray-200 relative group">
                            <img
                                src={`${API_URL}/thumbnail/${photo.id}`}
                                alt="Photo"
                                className="w-full h-full object-cover"
                                loading="lazy"
                            />
                            <div className="absolute bottom-0 left-0 right-0 bg-black/50 text-white text-xs p-2 opacity-0 group-hover:opacity-100 transition-opacity">
                                {new Date(photo.timestamp).getFullYear()}
                            </div>
                        </div>
                    ))}
                </div>
            )}
        </div>
    );
}
