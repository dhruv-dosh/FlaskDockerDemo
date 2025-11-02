from flask import Flask, render_template_string, jsonify
import os

app = Flask(__name__)

# HTML template
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Flask Demo App</title>
    <style>
        body {
            font-family: Arial, sans-serif;
            max-width: 800px;
            margin: 50px auto;
            padding: 20px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            min-height: 100vh;
        }
        .container {
            background: white;
            padding: 40px;
            border-radius: 10px;
            box-shadow: 0 10px 25px rgba(0,0,0,0.2);
        }
        h1 {
            color: #333;
            text-align: center;
        }
        .info {
            background: #f0f0f0;
            padding: 15px;
            border-radius: 5px;
            margin: 20px 0;
        }
        .btn {
            background: #667eea;
            color: white;
            padding: 10px 20px;
            border: none;
            border-radius: 5px;
            cursor: pointer;
            font-size: 16px;
        }
        .btn:hover {
            background: #764ba2;
        }
        #response {
            margin-top: 20px;
            padding: 15px;
            background: #e8f5e9;
            border-radius: 5px;
            display: none;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🐍 Flask Demo Application updated</h1>
        <div class="info">
            <h3>App Information:</h3>
            <p><strong>Environment:</strong> {{ env }}</p>
            <p><strong>Python Version:</strong> {{ python_version }}</p>
            <p>This is a simple Flask application running in Docker!</p>
        </div>
        <button class="btn" onclick="testAPI()">Test API Endpoint</button>
        <div id="response"></div>
    </div>
    
    <script>
        function testAPI() {
            fetch('/api/hello')
                .then(response => response.json())
                .then(data => {
                    const div = document.getElementById('response');
                    div.innerHTML = '<h3>API Response:</h3><pre>' + JSON.stringify(data, null, 2) + '</pre>';
                    div.style.display = 'block';
                });
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    import sys
    return render_template_string(
        HTML_TEMPLATE,
        env=os.getenv('FLASK_ENV', 'production'),
        python_version=sys.version.split()[0]
    )

@app.route('/api/hello')
def api_hello():
    return jsonify({
        'message': 'Hello from Flask!',
        'status': 'success',
        'container': os.getenv('HOSTNAME', 'localhost')
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)