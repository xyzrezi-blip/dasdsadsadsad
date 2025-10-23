#!/usr/bin/env python3
"""
Main server entry point with Flask backend and automated features
"""
import os
import sys
import logging

# Add backend to path
sys.path.insert(0, os.path.dirname(__file__))

from backend.app import app
from backend.database import init_db
from backend.scheduler import start_refresh_system

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

if __name__ == '__main__':
    logger.info("Initializing esports betting analyzer...")
    
    # Initialize database
    logger.info("Setting up database...")
    engine = init_db()
    logger.info("Database initialized")
    
    # Start automated refresh system (background tasks)
    logger.info("Starting automated refresh system...")
    start_refresh_system(engine)
    logger.info("Refresh system started")
    
    # Run Flask application
    port = int(os.environ.get('PORT', 5000))
    logger.info(f"Starting Flask server on port {port}...")
    
    app.run(
        host='0.0.0.0',
        port=port,
        debug=False,
        threaded=True
    )
