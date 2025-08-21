


# Live Background Blur Using Computer Vision

Bring real-time background blurring to your webcam feed using deep learning object segmentation with YOLO-based masks. This project processes live video (or static images) and blurs everything except the detected foreground, giving you a clean, distraction-free display—perfect for video calls, streaming, and privacy scenarios.


##  Table of Contents

- [Features](#features)  
- [Use Cases](#use-cases)  
- [How It Works](#how-it-works)  
- [Installation](#installation)  
- [Usage](#usage)  
- [Configuration Options](#configuration-options)  
- [Troubleshooting](#troubleshooting)  
- [Contributing](#contributing)  
- [License](#license)  

---

##  Features

- **Live background blur** using a YOLO-based segmentation model to isolate foreground(s).
- **Supports both image and video input** (e.g., webcam).
- Efficiently combines blurred background and sharp foreground.
- Easily maintainable and extendable with your own models or enhancements.

---

##  Use Cases

1. **Video Conferencing:** Keep the focus on you—blur out your room or surroundings during Zoom, Meet, Teams calls.  
2. **Live Streaming:** Add a polished, professional look to your streams by masking out background distractions.  
3. **Privacy Protection:** Hide sensitive background information when broadcasting or screen-sharing in public places.  
4. **Creative Visual Effects:** Easily integrate into tutorials, presentations, or creative projects where focus needs highlighting.

---

##  How It Works

1. **Model Inference:** Run a YOLO-based segmentation model to obtain masks identifying foreground objects (like a person).  
2. **Mask Processing:** Combine multiple masks into a single binary mask.  
3. **Blur Application:**  
   - Apply Gaussian blur to the original frame to create a softened background.  
   - Use the binary mask to extract and preserve the foreground sharply.  
   - Invert the mask to maintain the blurred background only.  
4. **Compose Final Frame:** Overlay the sharp foreground onto the blurred background perfectly, without brightness artifacts.

---

##  Installation

```bash
git clone https://github.com/arif124713/live-background-blur-using-computer-vision.git
cd live-background-blur-using-computer-vision
pip install -r requirements.txt
# requirements.txt should include: torch, torchvision, opencv-python, numpy, etc.
````

---

## Usage

* **For Images:**

  ```bash
  python image.py --input path/to/image.jpg --output path/to/output.jpg
  ```

* **For Video / Webcam:**

  ```bash
  python video.py --source 0 --output path/to/output.mp4
  ```

  * `--source`: Set `0` or `1` for different webcams, or a file path for a video file.
  * `--output`: (Optional) Path to save the result as a video.

---

## Configuration Options

These can be set via command-line flags or inside the scripts:

| Option               | Description                                                |
| -------------------- | ---------------------------------------------------------- |
| `--blur-kernel-size` | Size of Gaussian kernel, default `105, 105`                |
| `--model-path`       | Path to the YOLO segmentation model weights                |
| `--threshold`        | Mask threshold to convert probabilities into a binary mask |
| `--display`          | Show the live feed window (default: `True`)                |

---

## Troubleshooting

* **Slow performance?**

  * Reduce frame size (e.g., to 640×480).
  * Switch to a faster, lightweight model (e.g., MobileNet-backed segmentation).

* **Foreground flickers or mask artifacts?**

  * Apply smoothing on mask: median or morphological operations can help.
  * Tune threshold or retrain segmentation model for better accuracy.

* **Blended brightness looks off?**

  * Make sure the mask is strictly binary (0 or 255), so combining with `cv2.bitwise_and` doesn’t brighten pixels unintentionally.

---

## Contributing

Contributions are very welcome! Feel free to:

* Improve mask processing (e.g., soften edges, anti-aliasing)
* Add support for other segmentation models like MediaPipe, MiDaS (depth-based), or DeepLabv3
* Optimize performance (e.g., GPU support, model quantization)
* Add a GUI or streamlining pipeline

To contribute, fork the repo, create a feature branch, and open a pull request. Please follow [GitHub flow](https://guides.github.com/introduction/flow/) best practices.

---

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

**Thanks for using this project!** If you found it useful or have ideas for improvements—feel free to reach out, open an issue, or submit a pull request!
