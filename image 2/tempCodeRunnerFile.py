from flask import Flask, render_template, request, flash, redirect, url_for, session, send_file
from werkzeug.utils import secure_filename
from flask_sqlalchemy import SQLAlchemy
import imageio.v2 as imageio  # Correct import for newer versions
from datetime import timedelta
from itsdangerous import URLSafeTimedSerializer
import os
import cv2
import numpy as np
import re  # Add this import at the top of your file

from PIL import Image
from werkzeug.security import generate_password_hash, check_password_hash
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'png', 'webp', 'jpg', 'jpeg', 'gif'}