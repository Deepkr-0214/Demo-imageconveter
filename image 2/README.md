# Image Processing Web Application

A Flask-based web application that provides image processing capabilities with user authentication. Users can upload images and apply various transformations like format conversion, resizing, rotation, and more.

## Features

- **User Authentication**: Secure signup/login system with password hashing
- **Image Processing**: Multiple operations including:
  - Format conversion (JPG, PNG, WebP, GIF, PDF, etc.)
  - Image resizing
  - Grayscale conversion
  - Rotation and flipping
  - Various format outputs
- **Responsive Design**: Clean and modern UI with Bootstrap
- **File Upload**: Secure file upload with validation
- **Download**: Processed images can be downloaded
- **Contact Form**: Users can send messages to admin

## Tech Stack

- **Backend**: Flask (Python)
- **Database**: SQLite with SQLAlchemy ORM
- **Frontend**: HTML5, CSS3, JavaScript, Bootstrap
- **Image Processing**: OpenCV, PIL/Pillow, imageio
- **Security**: Werkzeug for password hashing

## Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/image-processing-app.git
cd image-processing-app
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Run the application:
```bash
python main.py
```

5. Open your browser and navigate to `http://localhost:5000`

## Project Structure

```
image-processing-app/
├── main.py                 # Main Flask application
├── requirements.txt        # Python dependencies
├── runtime.txt           # Python runtime version
├── vercel.json           # Vercel deployment config
├── instance/
│   └── users.db          # SQLite database
├── static/
│   ├── css/              # Stylesheets
│   ├── js/               # JavaScript files
│   ├── images/           # Static images
│   └── video/            # Video files
├── templates/
│   ├── index.html        # Home page
│   ├── login.html        # Login page
│   ├── signup.html       # Registration page
│   ├── about.html        # About page
│   ├── contact.html      # Contact page
│   └── how.html          # How-to guide
├── uploads/              # User uploaded images
└── README.md
```

## Usage

1. **Sign Up**: Create a new account with email and password
2. **Login**: Access your account with credentials
3. **Upload Image**: Click "Edit" and upload your image
4. **Process Image**: Select desired operation and parameters
5. **Download**: Download the processed image

## Supported Operations

- **Format Conversion**: JPG, PNG, WebP, GIF, PDF, BMP, TIFF, HEIC, APNG, ICO, RAW, DNG, EXR, HDR
- **Image Resizing**: Custom width and height
- **Color Conversion**: Grayscale
- **Transformations**: Rotation, flipping
- **Special Formats**: Animated GIF, PDF conversion

## Security Features

- Password hashing using Werkzeug
- Input validation and sanitization
- Secure file upload handling
- Session management
- CSRF protection

## Deployment

The application is configured for deployment on:
- **Vercel**: Ready for serverless deployment
- **Heroku**: Compatible with Heroku deployment
- **Local**: Can run locally with Python

## Contributing

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Contact

For questions or suggestions, please contact through the contact form on the website or create an issue on GitHub.
