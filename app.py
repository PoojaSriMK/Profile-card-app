from flask import Flask, render_template, request

app = Flask(__name__)

def process_post_request(req):
    data = req.form
    name = data.get('name', '').strip()
    bio = data.get('bio', '').strip()
    image_url = data.get('image_url', '').strip()
    
    if not name:
        name = "Anonymous User"
    if not bio:
        bio = "No bio provided"
    if not image_url:
        image_url = "https://via.placeholder.com/150"
    
    profile_data = {
        'name': name,
        'bio': bio,
        'image_url': image_url
    }
    return profile_data

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        profile_data = process_post_request(request)
        return render_template('profile.html', profile=profile_data)
    return render_template('index.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)