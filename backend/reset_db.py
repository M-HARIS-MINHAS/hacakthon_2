"""
Database reset script - drops and recreates all tables.
WARNING: This will delete all existing data!
"""
from src.db import engine
from src.models.task import SQLModel

def reset_database():
    """Drop all tables and recreate them with the current schema."""
    print("⚠️  WARNING: This will delete all existing data!")
    response = input("Are you sure you want to continue? (yes/no): ")
    
    if response.lower() != 'yes':
        print("❌ Database reset cancelled.")
        return
    
    print("🗑️  Dropping all tables...")
    SQLModel.metadata.drop_all(engine)
    
    print("✨ Creating tables with new schema...")
    SQLModel.metadata.create_all(engine)
    
    print("✅ Database reset complete!")

if __name__ == "__main__":
    reset_database()
