import { useEffect, useState } from 'react';
import axios from 'axios';
import { Link } from 'react-router-dom';

const API_URL = 'http://localhost:8000';

export default function People() {
    const [people, setPeople] = useState([]);

    useEffect(() => {
        fetchPeople();
    }, []);

    const fetchPeople = async () => {
        try {
            const res = await axios.get(`${API_URL}/people`);
            setPeople(res.data);
        } catch (err) {
            console.error(err);
        }
    };

    return (
        <div>
            <h2 className="text-3xl font-bold text-gray-900 mb-8">People</h2>

            <div className="grid grid-cols-2 md:grid-cols-4 lg:grid-cols-6 gap-6">
                {people.map((person) => (
                    <Link to={`/people/${person.id}`} key={person.id} className="group">
                        <div className="aspect-square rounded-full overflow-hidden bg-gray-200 mb-3 border-2 border-transparent group-hover:border-blue-500 transition-all">
                            {person.cover_photo_id ? (
                                <img
                                    src={`${API_URL}/thumbnail/${person.cover_photo_id}`}
                                    alt={person.name}
                                    className="w-full h-full object-cover"
                                />
                            ) : (
                                <div className="w-full h-full flex items-center justify-center text-gray-400">
                                    No Image
                                </div>
                            )}
                        </div>
                        <h3 className="text-center font-medium text-gray-900 group-hover:text-blue-600">{person.name}</h3>
                    </Link>
                ))}
            </div>
        </div>
    );
}
