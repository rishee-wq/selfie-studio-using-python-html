import sys
import os
import base64
import json
from pathlib import Path
from datetime import datetime
from PIL import Image
from io import BytesIO
from PyQt6.QtWidgets import QApplication, QMainWindow
from PyQt6.QtWebEngineWidgets import QWebEngineView
from PyQt6.QtWebEngineCore import QWebEngineSettings, QWebEnginePage
from PyQt6.QtCore import QUrl, QTimer, pyqtSignal, QObject, QCoreApplication, Qt
from PyQt6.QtWebChannel import QWebChannel
from http.server import HTTPServer, SimpleHTTPRequestHandler
from threading import Thread


class ImageHandler(QObject):
    """Handle image operations and communicate with JS via WebChannel"""
    
    def __init__(self):
        super().__init__()
        self.gallery = []
        self.max_gallery = 12
        self.downloads_folder = Path.home() / "Downloads" / "selfie_studio"
        self.downloads_folder.mkdir(exist_ok=True)
        self.last_captured = None
    
    def save_photo(self, image_data: str) -> dict:
        """Save photo from base64 data"""
        try:
            # Remove data URL prefix if present
            if ',' in image_data:
                image_data = image_data.split(',')[1]
            
            # Decode image
            image_bytes = base64.b64decode(image_data)
            img = Image.open(BytesIO(image_bytes))
            
            # Save to disk
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f'selfie_{timestamp}.png'
            filepath = self.downloads_folder / filename
            img.save(filepath, 'PNG')
            
            # Update gallery
            self.gallery.insert(0, filename)
            if len(self.gallery) > self.max_gallery:
                old_file = self.downloads_folder / self.gallery.pop()
                if old_file.exists():
                    old_file.unlink()
            
            self.last_captured = filename
            print(f"✓ Photo saved: {filename}")
            
            return {
                'success': True,
                'filename': filename,
                'path': str(filepath),
                'gallery_count': len(self.gallery)
            }
        except Exception as e:
            print(f"✗ Error saving photo: {e}")
            return {'success': False, 'error': str(e)}
    
    def get_gallery(self) -> list:
        """Get list of saved photos"""
        try:
            photos = []
            if self.downloads_folder.exists():
                for f in sorted(self.downloads_folder.glob('*.png'), reverse=True)[:self.max_gallery]:
                    photos.append({
                        'filename': f.name,
                        'path': str(f),
                        'size': f.stat().st_size
                    })
            return photos
        except Exception as e:
            print(f"Error getting gallery: {e}")
            return []
    
    def delete_photo(self, filename: str) -> dict:
        """Delete a photo"""
        try:
            filepath = self.downloads_folder / filename
            if filepath.exists() and filename.endswith('.png'):
                filepath.unlink()
                if filename in self.gallery:
                    self.gallery.remove(filename)
                print(f"✓ Deleted: {filename}")
                return {'success': True}
            return {'success': False, 'error': 'File not found'}
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def clear_gallery(self) -> dict:
        """Clear all photos"""
        try:
            for f in self.downloads_folder.glob('*.png'):
                f.unlink()
            self.gallery.clear()
            self.last_captured = None
            print("✓ Gallery cleared")
            return {'success': True}
        except Exception as e:
            return {'success': False, 'error': str(e)}


class LocalHTTPHandler(SimpleHTTPRequestHandler):
    """HTTP handler that serves files from the app directory"""
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(Path(__file__).parent), **kwargs)
    
    def end_headers(self):
        """Add security headers for camera access"""
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods', 'GET, POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers', 'Content-Type')
        self.send_header('Permissions-Policy', 'camera=*, microphone=*')
        super().end_headers()
    
    def log_message(self, format, *args):
        """Suppress HTTP logging"""
        pass


class SelfieStudioApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("📷 Modern Selfie Studio")
        self.setGeometry(100, 100, 1280, 850)
        
        # Initialize image handler
        self.image_handler = ImageHandler()
        
        # Start local HTTP server in background
        self.start_local_server()
        
        # Create web view
        self.browser = QWebEngineView()
        self.setCentralWidget(self.browser)
        
        # Enable camera access on the page
        settings = self.browser.settings()
        settings.setAttribute(QWebEngineSettings.WebAttribute.JavascriptEnabled, True)
        
        # Connect permission requests to auto-grant camera access
        self.browser.page().featurePermissionRequested.connect(self.handle_permission)
        
        # Setup WebChannel for JS-Python communication
        self.channel = QWebChannel()
        self.channel.registerObject("imageHandler", self.image_handler)
        try:
            self.browser.page().setWebChannel(self.channel)
        except Exception as e:
            print("⚠️ setWebChannel failed:", e)

        # Log when page finishes loading
        try:
            self.browser.page().loadFinished.connect(lambda ok: print("🌍 page load finished:", ok))
        except Exception as e:
            print("⚠️ loadFinished connect failed:", e)
        
        # Load from localhost instead of file://
        self.browser.load(QUrl("http://localhost:8888"))
        print("📱 Selfie Studio loaded from http://localhost:8888")
        print("✓ Camera access enabled")
    
    def handle_permission(self, url, feature):
        """Handle feature permission requests (camera, microphone, etc)"""
        print(f"📷 Permission requested: {feature}")
        # Auto-grant camera permission using correct enum
        try:
            self.browser.page().setFeaturePermission(url, feature, QWebEnginePage.PermissionPolicy.PermissionGrantedByUser)
            print("✅ Permission granted")
        except Exception as e:
            print("⚠️ Failed to set permission:", e)
    
    def start_local_server(self):
        """Start a local HTTP server to serve files"""
        server_address = ('localhost', 8888)
        httpd = HTTPServer(server_address, LocalHTTPHandler)
        
        # Run server in background thread
        server_thread = Thread(target=httpd.serve_forever, daemon=True)
        server_thread.start()
        print("🌐 Local server started on http://localhost:8888")


def main():
    # Workaround for blank white QWebEngine rendering on some Windows GPU/drivers:
    # disable GPU and force software OpenGL before creating QApplication.
    os.environ.setdefault('QTWEBENGINE_CHROMIUM_FLAGS', '--disable-gpu --disable-gpu-compositing --disable-software-rasterizer --disable-accelerated-2d-canvas')
    # Force software OpenGL rendering
    os.environ.setdefault('QT_OPENGL', 'software')
    try:
        QCoreApplication.setAttribute(Qt.ApplicationAttribute.AA_UseSoftwareOpenGL)
    except Exception:
        pass

    app = QApplication(sys.argv)
    window = SelfieStudioApp()
    window.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()
