# Local Photos App

A privacy-focused, local-first alternative to Google Photos. This application allows you to index, organize, and explore your personal photo collection entirely on your own machine, without relying on cloud services.

## 🌟 Key Features

- **Automatic Scanning**: Indexes photos from a local directory, extracting EXIF metadata for organization.
- **Local AI Processing**: Uses on-device face detection and recognition to group photos by people.
- **Timeline View**: Browse your entire collection chronologically.
- **"Moments" (On This Day)**: Rediscover memories from previous years on the current date.
- **People Organization**: Automatically identifies and groups faces, allowing you to name and browse photos of specific people.
- **Privacy First**: No data or images ever leave your computer. All processing and storage are local.

## 🛠 Tech Stack

### Backend
- **FastAPI**: High-performance web framework for the API.
- **SQLAlchemy**: SQL toolkit and ORM (using **SQLite**).
- **Pillow**: Image processing library for thumbnail generation and metadata extraction.
- **face_recognition**: Local AI library for face detection and identification.

### Frontend
- **React**: UI library for building the web interface.
- **Vite**: Modern frontend build tool.
- **Tailwind CSS**: Utility-first CSS framework for styling.
- **Axios**: Promise-based HTTP client for API communication.

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+
- npm

### Installation

1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd local_photos_app
   ```

2. **Setup Backend**:
   ```bash
   cd backend
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   cd ..
   ```

3. **Setup Frontend**:
   ```bash
   cd frontend
   npm install
   cd ..
   ```

### Running the App

You can start both the backend and frontend simultaneously using the provided script:

```bash
chmod +x start.sh
./start.sh
```

- **Frontend**: Accessible at `http://localhost:5173`
- **Backend API**: Running at `http://localhost:8000`

## 📂 Project Structure

- `backend/`: FastAPI application, database models, and AI processing logic.
- `frontend/`: React application with Vite and Tailwind CSS.
- `photos/`: Default directory for scanning photos (can be configured).
- `storage/`: Local storage for generated thumbnails and other assets.
- `start.sh`: Utility script to run the full application.

## 🔒 Privacy & Security

This application is designed to run entirely offline. It does not require an internet connection for its core functionality, ensuring your personal photos and metadata remain private and secure on your local hardware.
