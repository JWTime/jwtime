"""Reproduce the Italian review assets from real screenshots, without redrawing UI.

Run with the app's PySide6 environment. The optional argument imports the user's
original Media capture once; only its blurred version is retained in the site.
"""

from __future__ import annotations

import hashlib
import os
from pathlib import Path
import subprocess
import sys

os.environ["QT_QPA_PLATFORM"] = "offscreen"
RECIPE = Path(__file__).resolve().parent
SITE = RECIPE.parent.parent
sys.path.insert(0, str(SITE.parent))

from PySide6.QtCore import QRect, Qt  # noqa: E402
from PySide6.QtGui import QColor, QFont, QImage, QPainter, QPainterPath  # noqa: E402
from PySide6.QtWidgets import QApplication  # noqa: E402

from tools.website_screenshots.runner import _apply_processing  # noqa: E402
from utils.font_loader import load_application_fonts, load_screenshot_system_fonts  # noqa: E402

BASE = "62fbd848e3212d61189638abc5740284314e08da"
ORIGINAL_MEDIA_SHA256 = "5da0f325c67e6ace297038edb2de00a98e1e232c828ab67b6da73d464c740a58"
THUMBNAILS = [(39, y, 255, 144) for y in (180, 366, 797, 983, 1169, 1444)]
OUTPUT = SITE / "images/manual/it"


def save(image: QImage, path: Path) -> None:
    if image.isNull() or not image.save(str(path)):
        raise RuntimeError(f"Cannot save {path}")
    print(f"{path.name}: {image.width()} x {image.height()}")


def main() -> None:
    app = QApplication([])
    load_application_fonts()
    load_screenshot_system_fonts()
    sanitized = RECIPE / "media-source-blurred.png"
    if len(sys.argv) == 2:
        source = Path(sys.argv[1]).read_bytes()
        if hashlib.sha256(source).hexdigest() != ORIGINAL_MEDIA_SHA256:
            raise ValueError("Unexpected Media source: review thumbnail coordinates first")
        media = QImage.fromData(source)
        if (media.width(), media.height()) != (787, 2041):
            raise ValueError("Unexpected Media source dimensions")
        for coordinates in THUMBNAILS:
            rect = QRect(*coordinates)
            # Remove thumbnail detail; smooth enlargement leaves only broad colours.
            patch = media.copy(rect).scaled(8, 5, Qt.AspectRatioMode.IgnoreAspectRatio,
                                            Qt.TransformationMode.SmoothTransformation)
            patch = patch.scaled(rect.size(), Qt.AspectRatioMode.IgnoreAspectRatio,
                                 Qt.TransformationMode.SmoothTransformation)
            painter = QPainter(media)
            clip = QPainterPath()
            clip.addRoundedRect(rect.toRectF(), 12, 12)
            painter.setClipPath(clip)
            painter.drawImage(rect.topLeft(), patch)
            painter.end()
        save(media, sanitized)
    media = QImage(str(sanitized))
    if media.isNull():
        raise ValueError("Import the original Media screenshot before generating assets")
    annotations = []
    for label, annotation_rect, pos, color in [
        ("1", [20, 102, 747, 50], [44, 72, 0, 0], "#2ecc71"),
        ("2", [20, 168, 747, 1432], [291, 1550, 0, 0], "#ffb020"),
        ("3", [270, 1987, 498, 53], [280, 1994, 0, 0], "#ff4fd8"),
        ("4", [16, 1987, 209, 53], [74, 1955, 0, 0], "#2f9cff"),
    ]:
        annotations.append({"label": label, "rect": annotation_rect, "label_pos": pos,
                            "color": color, "font_size": 22, "label_style": "badge",
                            "label_width": 44, "label_height": 34, "label_radius": 9,
                            "line_width": 3})
    save(_apply_processing(media, {"annotations": annotations}),
         OUTPUT / "media-window-annotata-v4-5.png")
    save(media.copy(QRect(30, 1625, 728, 339)), OUTPUT / "media-window-musica-v4-5.png")

    # Keep the original 84 x 84 square, its antialiased edge, and all surrounding pixels.
    for stem in ("schermo-pubblico-scrittura-logo", "schermo-pubblico-countdown-scrittura",
                 "messaggio-pubblico-parziale"):
        old_path = f"images/manual/it/{stem}-v4-2.png"
        original = subprocess.check_output(["git", "-C", str(SITE), "show", f"{BASE}:{old_path}"])
        screen = QImage.fromData(original)
        if (screen.width(), screen.height()) != (1004, 565):
            raise ValueError("Unexpected public screen dimensions")
        square = QRect(846, 406, 84, 84)
        painter = QPainter(screen)
        painter.setClipRect(square)
        painter.fillRect(square.adjusted(1, 1, -1, -1), QColor(52, 52, 52))
        font = QFont("Arial")
        font.setPixelSize(26)
        painter.setFont(font)
        painter.setPen(QColor("#000000"))
        painter.drawText(square, Qt.AlignmentFlag.AlignCenter, "LOGO")
        painter.end()
        save(screen, OUTPUT / f"{stem}-v4-5.png")
    app.quit()


if __name__ == "__main__":
    main()
