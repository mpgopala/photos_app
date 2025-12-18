import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Layout from './components/Layout';
import Timeline from './pages/Timeline';
import People from './pages/People';
import PersonDetail from './pages/PersonDetail';
import Moments from './pages/Moments';

function App() {
    return (
        <BrowserRouter>
            <Routes>
                <Route path="/" element={<Layout />}>
                    <Route index element={<Timeline />} />
                    <Route path="people" element={<People />} />
                    <Route path="people/:id" element={<PersonDetail />} />
                    <Route path="moments" element={<Moments />} />
                </Route>
            </Routes>
        </BrowserRouter>
    );
}

export default App;
