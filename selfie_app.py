from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.camera import Camera
from kivy.uix.button import Button
from pathlib import Path
import os


class SelfieApp(App):
    def build(self):
        # Initialize camera widget
        self.obj_camera = Camera(play=True, index=0, resolution=(640, 480))
        
        # Create a button to take selfie
        obj_button = Button(text="Click")
        obj_button.size_hint = (.6, .3)
        obj_button.pos_hint = {'x': .2, 'y': .2}
        obj_button.bind(on_press=self.selfie_take) # type: ignore
        
        # Layout with camera and button vertically stacked
        obj_layout = BoxLayout(orientation='vertical')
        obj_layout.add_widget(self.obj_camera)
        obj_layout.add_widget(obj_button)
        return obj_layout


    def selfie_take(self, *args):
        # Save selfie to Downloads folder as demoselfie.png
        downloads_folder = str(Path.home() / "Downloads")
        image_path = os.path.join(downloads_folder, 'demoselfie.png')
        print(f"Image will be saved at: {image_path}")
        if self.obj_camera.texture:
            self.obj_camera.export_to_png(image_path)
            print("Image saved.")
        else:
            print("Camera feed not available.")


if __name__ == "__main__":
    SelfieApp().run()
