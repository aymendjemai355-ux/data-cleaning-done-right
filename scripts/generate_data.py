import pandas as pd
import numpy as np
import random

def generate_messy_data(n_rows=100):
    data = {
        'order_id': [f'ORD-{random.randint(1000, 9999)}' for _ in range(n_rows)],
        'customer_name': [random.choice(['Djemai Mohamed Aymen', 'Aymen Djemai', ' djemai aymen ', 'AYMEN', 'Doe John', 'John DOE', None]) for _ in range(n_rows)],
        'purchase_date': [random.choice(['2024-01-01', '01/02/2024', '2024.03.01', 'NaN', '2024-12-31']) for _ in range(n_rows)],
        'amount': [random.choice([100.5, 200.0, '300,50', -50.0, np.nan, 50000.0]) for _ in range(n_rows)],
        'category': [random.choice(['Electronics', 'electronics', '  ELECTRONICS  ', 'Books', 'books', 'None']) for _ in range(n_rows)],
        'status': [random.choice(['Completed', 'Pending', 'Cancelled', 'COMPLETED', None]) for _ in range(n_rows)]
    }
    
    df = pd.DataFrame(data)
    
    # Add some duplicates
    duplicates = df.head(5).copy()
    df = pd.concat([df, duplicates], ignore_index=True)
    
    # Save to CSV
    df.to_csv('c:/Advanced Nano Banana/data-cleaning-done-right/data/messy_sales_data.csv', index=False)
    print("Messy dataset generated successfully at /data/messy_sales_data.csv")

if __name__ == "__main__":
    generate_messy_data()
