#!/usr/bin/env python3
"""
Script to add default roles (admin and member) to the database.
Run this script after setting up the database to populate initial roles.
"""

import sys
import os
from sqlalchemy.orm import Session
from sqlalchemy.exc import IntegrityError

# Add the parent directory to the path so we can import from app
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app.db.session import SessionLocal
from app.models.role import Role


def add_default_roles():
    """Add admin and member roles to the database."""
    db: Session = SessionLocal()
    
    try:
        # Define the default roles
        default_roles = [
            {
                "name": "admin",
                "description": "Administrator role with full system access"
            },
            {
                "name": "member", 
                "description": "Standard member role with basic access"
            }
        ]
        
        print("Adding default roles to the database...")
        
        for role_data in default_roles:
            # Check if role already exists
            existing_role = db.query(Role).filter(Role.name == role_data["name"]).first()
            
            if existing_role:
                print(f"Role '{role_data['name']}' already exists. Skipping...")
            else:
                # Create new role
                new_role = Role(
                    name=role_data["name"],
                    description=role_data["description"]
                )
                db.add(new_role)
                print(f"Added role: {role_data['name']} - {role_data['description']}")
        
        # Commit the changes
        db.commit()
        print("\n✅ Successfully added default roles to the database!")
        
        # Display all roles
        print("\n📋 Current roles in the database:")
        all_roles = db.query(Role).all()
        for role in all_roles:
            print(f"  - {role.name}: {role.description}")
            
    except IntegrityError as e:
        db.rollback()
        print(f"❌ Error: {e}")
        print("This might be due to duplicate role names.")
    except Exception as e:
        db.rollback()
        print(f"❌ Unexpected error: {e}")
    finally:
        db.close()


if __name__ == "__main__":
    print("🚀 Starting role creation script...")
    add_default_roles()
    print("🏁 Script completed!")
