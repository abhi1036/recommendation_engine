# Recommendations Service README

## Standalone Recommendations Service

This is an independently runnable recommendations service that provides personalized vendor recommendations for wedding planning.

### Features
- Personalized recommendations based on user interactions
- Vendor categorization  
- Trending vendors
- Health checks
- Database interaction logging

### Setup

1. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment:
```bash
cp .env.example .env
# Edit .env with your database URL and configuration
```

4. Run the service:
```bash
python run.py
```

The service will start on `http://localhost:5001`

### API Endpoints

#### GET `/`
Returns status message

#### GET `/health`
Health check endpoint

#### GET `/api/recommendations/recommendations/<user_id>`
Get personalized recommendations for a user

Query parameters:
- `city`: Optional city name
- `wedding_venue`: Optional venue
- `limit`: Number of recommendations (default: 50)

Example:
```
GET /api/recommendations/recommendations/123?city=mumbai&limit=20
```

#### POST `/api/recommendations/interact`
Log user interaction with vendors

Request body:
```json
{
  "user_id": 123,
  "vendor_id": 456,
  "vendor_subcategory_data_id": 789,
  "action": "click",
  "value": {}
}
```

#### GET `/api/recommendations/trending`
Get trending vendors

### Database Schema

The service uses the following models:
- `User`: Wedding planning users
- `Vendor`: Vendor businesses
- `VendorType`: Type of vendors (catering, photography, etc.)
- `VendorSubcategory`: Subcategories within vendor types
- `VendorSubcategoryData`: Detailed vendor service data
- `UserInteraction`: User interactions with vendors

### Development

To extend the recommendation engine:

1. Implement logic in `services/recommendation_engine.py`
2. Add common patterns to `services/cache.py`
3. Register new routes in `routes/` directory
4. Update models in `models/` if needed

### Deployment

For production:
1. Set `FLASK_DEBUG=False` in .env
2. Use a WSGI server like Gunicorn:
   ```bash
   gunicorn -w 4 -b 0.0.0.0:5001 "app_back:create_app()"
   ```
3. Use a reverse proxy (nginx) for load balancing
4. Set up proper logging and monitoring
