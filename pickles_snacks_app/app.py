from flask import Flask, render_template, request, redirect, url_for
import boto3
import os

app = Flask(__name__)

# Initialize DynamoDB resource (Ensure your AWS credentials are set locally or via IAM on EC2)
dynamodb = boto3.resource('dynamodb', region_name='us-east-1') # Change region if needed
table = dynamodb.Table('Products') 

@app.route('/')
def index():
    # Fetch items from DynamoDB to display on the frontend
    try:
        response = table.scan()
        products = response.get('Items', [])
    except Exception as e:
        print(f"Error fetching from DynamoDB: {e}")
        # Fallback dummy data if DB isn't ready
        products = [
            {'ProductID': '1', 'Name': 'Mango Pickle', 'Price': '150', 'Stock': '20'},
            {'ProductID': '2', 'Name': 'Spicy Mixture Snack', 'Price': '100', 'Stock': '50'}
        ]
    return render_template('index.html', products=products)

@app.route('/order', methods=['POST'])
def order():
    product_id = request.form.get('product_id')
    # Here you would typically add logic to update an 'Orders' table 
    # and reduce the stock in the 'Products' table.
    print(f"Order placed for Product ID: {product_id}")
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)