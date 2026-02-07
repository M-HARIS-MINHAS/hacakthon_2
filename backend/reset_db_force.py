"""
Database reset script - drops and recreates all tables.
WARNING: This will delete all existing data!
Run with: python reset_db_force.py
"""
from src.db import engine
from src.models.task import SQLModel

def reset_database():
    """Drop all tables and recreate them with the current schema."""
    print("🗑️  Dropping all tables...")
    SQLModel.metadata.drop_all(engine)
    
    print("✨ Creating tables with new schema...")
    SQLModel.metadata.create_all(engine)
    
    print("✅ Database reset complete!")
    print("📝 Tables created:")
    print("   - user (with UUID auto-generation)")
    print("   - task")
    print("   - authenticationsession")

if __name__ == "__main__":
    print("⚠️  WARNING: This will delete all existing data!")
    reset_database()
