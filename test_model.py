from models.parking_model import ParkingModel
from datetime import datetime
import pandas as pd

def test_model():
    print("Testing SmartPark Recommender System...")
    print("-" * 50)
    
    try:
        # Initialize model
        model = ParkingModel('data/historical_data.csv', 'data/Agra_ParkingLots.csv')
        
        # Test cases
        test_cases = [
            {
                'location': "Taj Mahal",
                'time': datetime.now().replace(hour=9),
                'description': 'Morning tourist rush at Taj Mahal'
            },
            {
                'location': "Agra Fort",
                'time': datetime.now().replace(hour=14),
                'description': 'Afternoon visit to Agra Fort'
            },
            {
                'location': "Sadar Bazaar",
                'time': datetime.now().replace(hour=11),
                'description': 'Shopping at Sadar Bazaar'
            }
        ]
        
        # Run tests
        for case in test_cases:
            print(f"\nTest Case: {case['description']}")
            print(f"Location: {case['location']}")
            print(f"Time: {case['time'].strftime('%H:%M')}")
            
            try:
                recommendations = model.get_recommendations(
                    case['location'],
                    time=case['time'],
                    max_distance=5
                )
                
                if recommendations:
                    print("\nTop 3 Recommended Parking Spots:")
                    for i, rec in enumerate(recommendations, 1):
                        print(f"\n{i}. {rec['location_name']}")
                        print(f"   Available Spaces: {rec['availability']:.0f}")
                        print(f"   Distance: {rec['distance']:.1f} km")
                        print(f"   Type: {rec['type']}")
                        print(f"   Total Capacity: {rec['capacity']}")
                else:
                    print("No recommendations found")
                    
            except Exception as e:
                print(f"Error: {str(e)}")
                
        print("\nModel Testing Complete!")
        print("-" * 50)
        
    except Exception as e:
        print(f"Failed to initialize model: {str(e)}")

if __name__ == "__main__":
    test_model() 