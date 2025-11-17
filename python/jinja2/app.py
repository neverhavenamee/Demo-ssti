from flask import Flask, request, render_template_string, render_template
import os
app = Flask(__name__)

# Set up PyCharm remote debugger
try:
    if os.environ.get("PYCHARM_DEBUG"):
        import pydevd_pycharm
        print("Connecting to PyCharm Debugger...")
        pydevd_pycharm.settrace(
            'host.docker.internal',
            port=12345,
            stdoutToServer=True,
            stderrToServer=True,
            suspend=False
        )
        print("Connected to PyCharm Debugger.")
except:
    print("Could not connect to PyCharm Debugger. Skipping...")

# Tempalte
GREETING_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Greetings</title>
    <link rel="stylesheet" href="https://cdn.simplecss.org/simple.min.css">
</head>
<body>
    <main>
        <h1>Hello, {}!</h1>
        <p>Welcome to our awesome application.</p>
    </main>
</body>
</html>
"""

# Homepage route
@app.route('/')
def index():
    return render_template('index.html')

# Greet route (takes a 'name' parameter from the URL)
@app.route('/greet')
def greet():
    name = request.args.get('name', 'Guest')

    template = GREETING_TEMPLATE.format(name)
    return render_template_string(template)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5001, use_reloader=False)

