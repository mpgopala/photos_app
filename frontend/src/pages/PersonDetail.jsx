import { useEffect, useState } from 'react';
import { useParams } from 'react-router-dom';
import axios from 'axios';

const API_URL = 'http://localhost:8000';

export default function PersonDetail() {
    const { id } = useParams();
    const [person, setPerson] = useState(null);
    const [photos, setPhotos] = useState([]);

    useEffect(() => {
        fetchPerson();
    }, [id]);

    const fetchPerson = async () => {
        try {
            const res = await axios.get(`${API_URL}/people/${id}`);
            setPerson(res.data.person);
            setPhotos(res.data.photos);
        } catch (err) {
            console.error(err);
        }
    };

    if (!person) return <div>Loading...</div>;

    return (
        <div>
            <h2 className="text-3xl font-bold text-gray-900 mb-8">{person.name}</h2>

            <div className="grid grid-cols-2 md:grid-cols-3 lg:grid-cols-4 xl:grid-cols-5 gap-4">
                {photos.map((photo) => (
                    <div key={photo.id} className="aspect-square rounded-lg overflow-hidden bg-gray-200">
                        <img
                            src={`${API_URL}/thumbnail/${photo.id}`}
                            alt="Photo"
                            className="w-full h-full object-cover"
                            loading="lazy"
                        />
                    </div>
                ))}
            </div>
        </div>
    );
}
