# FluxVid Studio

FluxVid Studio is a modular, extensible, GPU-accelerated multimodal generation app that composes Flux 2.0 (primary image generator), Z-Images (image control/refinement/conditioning), and Hunyuan 1.5 Video (video synthesis) into flexible pipelines.

## Project Structure

- `backend/`: The FastAPI backend application.
- `frontend/`: The React frontend application.
- `deployment/`: Dockerfiles and other deployment-related files.
- `docs/`: Documentation, including the API specification.

## Getting Started

### Prerequisites

- Docker
- Docker Compose

### Running the Application

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/fluxvid-studio.git
   ```
2. Navigate to the project directory:
   ```bash
   cd fluxvid-studio
   ```
3. Run the application using Docker Compose:
   ```bash
   docker-compose up
   ```

The frontend will be available at `http://localhost:3000` and the backend at `http://localhost:8000`.

## API

The API is documented using the OpenAPI 3.0 specification. You can find the API documentation in the `docs/api` directory.
