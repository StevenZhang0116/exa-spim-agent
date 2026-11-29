"""Open a Neuroglancer precomputed folder whose ``info`` object was stored without ``Content-Encoding``.

A precomputed folder on GCS keeps ``info`` as gzip bytes with ``Content-Encoding: gzip``, and a
reader receives JSON. Two folders of 789202 lack the header on that one object: its segmentation
source since 2026-11-27,
``from_google/789202/whole_brain_denoised/denoised.unet_tri_denoised_2370000_move_09_segment_09/``,
and ``..._segment_09_it2/`` beside it, the source of 2026-11-26. TensorStore hands the gzip bytes
on, the readers' ``is_precomputed`` says no, and they raise "Invalid image path". The shards of
the volumes are in order. The repository's credential can read the bucket and cannot change the
objects, so the object is decoded on our side.

``install(img_util)`` takes a reader module (``agentic_neuron_proofreader.utils.img_util`` in panda,
``segmentation_skeleton_metrics.utils.img_util`` in the capsule's environment) and puts a stand-in
in the place of the ``tensorstore`` module it calls. For a GCS folder whose ``info`` arrives as gzip
bytes, the stand-in opens the folder with a decoded copy of ``info`` laid over it (TensorStore's
``kvstack``; the copy is a temporary file). Every other folder is opened as before, so nothing
happens any more once the object carries the header, and this file with its five callers
(``evaluation/run_capsule_original.py``, ``labeled_cache/source_check.py``, the label stage of
``labeled_cache/build.py``, ``notebooks/evaluate_skeleton_metrics.py`` and
``notebooks/split_canonical_gap.py``) can then be deleted.
``decoded(img_util)`` lists the folders that needed it, for the record of a run.
"""
import atexit
import gzip
import json
import shutil
import tempfile
from pathlib import Path


class _KvStore:
    """``tensorstore.KvStore`` with ``open`` going through the stand-in."""

    def __init__(self, owner):
        self._owner = owner

    def __getattr__(self, name):
        return getattr(self._owner.tensorstore.KvStore, name)

    def open(self, spec, *args, **kwargs):
        return self._owner.tensorstore.KvStore.open(self._owner.kvstore(spec), *args, **kwargs)


class Decoding:
    """Stands in for the ``tensorstore`` module inside one reader module."""

    def __init__(self, tensorstore):
        self.tensorstore = tensorstore
        self.KvStore = _KvStore(self)
        self.copies = {}                    # (bucket, path) -> decoded copy of info, None when info reads as it is
        self._folder = None

    def __getattr__(self, name):
        return getattr(self.tensorstore, name)

    def open(self, spec, *args, **kwargs):
        if isinstance(spec, dict) and "kvstore" in spec:
            spec = {**spec, "kvstore": self.kvstore(spec["kvstore"])}
        return self.tensorstore.open(spec, *args, **kwargs)

    def kvstore(self, spec):
        """The kvstore spec as given or, for a GCS folder with an undecoded ``info``, a stack that
        serves the decoded copy in its place."""
        if not isinstance(spec, dict) or spec.get("driver") != "gcs":
            return spec
        key = (spec.get("bucket"), spec.get("path"))
        if key not in self.copies:
            self.copies[key] = self._copy(spec)
        if self.copies[key] is None:
            return spec
        return {"driver": "kvstack",
                "layers": [{"base": spec}, {"base": {"driver": "file", "path": str(self.copies[key])}, "exact": "info"}]}

    def _copy(self, spec):
        stored = self.tensorstore.KvStore.open(spec).result().read(b"info").result().value
        if not stored or stored[:2] != b"\x1f\x8b":
            return None
        text = gzip.decompress(stored)
        json.loads(text)                    # anything but JSON fails here and not inside the reader
        if self._folder is None:
            self._folder = Path(tempfile.mkdtemp(prefix="precomputed_info_"))
            atexit.register(shutil.rmtree, self._folder, ignore_errors=True)
        copy = self._folder / str(len(self.copies)) / "info"
        copy.parent.mkdir()
        copy.write_bytes(text)
        print(f"note: gs://{spec.get('bucket')}/{spec.get('path')}info holds gzip bytes without Content-Encoding; "
              "the volume is opened with a decoded copy of it", flush=True)
        return copy


def install(img_util):
    """Let the reader module ``img_util`` open folders whose ``info`` lacks ``Content-Encoding``."""
    if not isinstance(img_util.ts, Decoding):
        img_util.ts = Decoding(img_util.ts)


def decoded(img_util):
    """The ``gs://`` folders that the module opened with a decoded copy of their ``info``."""
    copies = img_util.ts.copies if isinstance(img_util.ts, Decoding) else {}
    return [f"gs://{bucket}/{path}" for (bucket, path), copy in copies.items() if copy is not None]
