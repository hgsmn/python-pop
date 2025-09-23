# Project Architecture

This document outlines the architecture of the project, which is based on the principles of **Clean Architecture**. This approach isolates the core business logic from external concerns like databases, frameworks, and APIs, making the application independent, testable, and easier to maintain.

The core rule of this architecture is the **Dependency Rule**: source code dependencies can only point inwards. Nothing in an inner layer can know anything at all about something in an outer layer.

---

## Directory Structure Breakdown

The project is organized into layers, each with a distinct responsibility.

### `src/

This is the main directory containing all the application's source code.

#### `src/core/` - The Core Layers

This is the heart of the application, containing the high-level business rules. It is divided into the Domain and Application layers.

*   **`src/core/domain/` (Domain Layer)**
    *   This is the innermost layer, representing the core business entities and rules. It has no dependencies on any other layer in the project.
    *   `models.py`: Defines the Pydantic models for the core business entities (e.g., `Recipe`). These are the fundamental data structures of the application.
    *   `repositories.py`: Defines the interfaces or "ports" for data persistence (e.g., `RecipeRepository`). It specifies *what* the application needs to do with data (e.g., "get a recipe by its ID"), but not *how* it's done.

*   **`src/core/application/` (Application Layer)**
    *   This layer contains the application-specific business logic and orchestrates the use cases. It depends on the Domain layer but not on any outer layers.
    *   `services.py`: Implements the application's use cases (e.g., `RecipeService`). It uses the domain models and repository interfaces to perform specific tasks like creating or retrieving a recipe.

#### `src/infrastructure/` - The Infrastructure Layer

This is the outermost layer, containing all the concrete implementations of external concerns. This layer depends on the core layers.

*   **`src/infrastructure/adapters/`**
    *   This directory contains the "adapters" that connect the core application to specific technologies.
    *   **`api/`**: An adapter for the web API.
        *   `routers.py`: Defines the FastAPI endpoints. It handles incoming HTTP requests, calls the appropriate methods in the `RecipeService`, and formats the HTTP responses. It acts as the entry point for user interaction.
    *   **`database/`**: An adapter for the database.
        *   `mongodb.py`: Provides the concrete implementation of the `RecipeRepository` interface defined in the domain layer. It contains all the logic for interacting with a MongoDB database, translating between the application's needs and the database's specific API.

#### Other Root Files

*   **`src/main.py`**: The main entry point of the application. It initializes the FastAPI application and includes the API routers.
*   **`src/config/`**: Contains application configuration.
    *   `settings.py`: Manages environment variables and application settings using Pydantic's `BaseSettings`.
*   **`tests/`**: Contains automated tests for the application.
*   **`pyproject.toml`**: The standard Python project file for managing dependencies and project metadata.
*   **`Dockerfile` & `docker-compose.yml`**: Files used to build and run the application and its services (like the MongoDB database) in Docker containers.
