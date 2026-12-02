from collections import OrderedDict
import io
import re
import threading
import uuid

import numpy as np
from PIL import Image


TOKEN = re.compile(r'^[a-f0-9]{32}$')


class ImagePreviewCache:
    def __init__(self, max_items=32, max_bytes=256 * 1024 * 1024):
        self.max_items = max_items
        self.max_bytes = max_bytes
        self._items = OrderedDict()
        self._total_bytes = 0
        self._lock = threading.Lock()

    def put(self, data: bytes) -> str:
        token = uuid.uuid4().hex
        size = len(data)
        with self._lock:
            self._items[token] = data
            self._total_bytes += size
            while len(self._items) > 2 and (len(self._items) > self.max_items or self._total_bytes > self.max_bytes):
                _, oldest = self._items.popitem(last=False)
                self._total_bytes -= len(oldest)
        return token

    def get(self, token: str):
        if not isinstance(token, str) or not TOKEN.fullmatch(token):
            return None
        with self._lock:
            data = self._items.get(token)
            if data is not None:
                self._items.move_to_end(token)
            return data


image_preview_cache = ImagePreviewCache()


class ImageEditCompare:
    @classmethod
    def INPUT_TYPES(cls):
        return {'required': {},
                'optional': {'image_a': ('IMAGE',), 'image_b': ('IMAGE',)}}

    RETURN_TYPES = ()
    FUNCTION = 'compare'
    CATEGORY = 'MediaAB'
    OUTPUT_NODE = True
    DESCRIPTION = 'Compare two images with a sliding divider, side by side, or by switching between them.'

    def compare(self, image_a=None, image_b=None, label_a='A · 原图', label_b='B · 处理后'):
        clips = []
        for image, label in ((image_a, label_a), (image_b, label_b)):
            if image is None:
                clips.append(None)
                continue
            pixels = np.clip(image[0].detach().cpu().numpy() * 255, 0, 255).round().astype(np.uint8)
            buffer = io.BytesIO()
            Image.fromarray(pixels).save(buffer, format='PNG', compress_level=1)
            token = image_preview_cache.put(buffer.getvalue())
            clips.append({'url': f'/media_ab/image/{token}', 'label': label})
        return {'ui': {'image_ab': [clips]}}
