import { BrowserRouter, Routes, Route } from 'react-router-dom';
import Layout from './components/Layout';
// Placeholder imports until files are created
import Dashboard from './pages/Dashboard';
import Profile from './pages/Profile';
import FoodScanner from './pages/FoodScanner';

function App() {
  return (
    <BrowserRouter>
      <Layout>
        <Routes>
          <Route path="/" element={<Dashboard />} />
          <Route path="/profile" element={<Profile />} />
          <Route path="/scan" element={<FoodScanner />} />
        </Routes>
      </Layout>
    </BrowserRouter>
  );
}

export default App;
