"""Make SuperSkeletor.py importable without Blender for the pure-Python renderer tests."""

import logging
import sys
import types
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


def _install_blender_stubs():
	if "bpy" in sys.modules:
		return
	bpy = types.ModuleType("bpy")
	bpy.app = types.SimpleNamespace(version_string="stub")
	bpy.types = types.ModuleType("bpy.types")
	for name in ("Panel", "Operator", "AddonPreferences", "PropertyGroup", "Action", "Scene"):
		setattr(bpy.types, name, type(name, (), {}))
	bpy.props = types.ModuleType("bpy.props")
	for name in ("StringProperty", "BoolProperty", "IntProperty", "FloatProperty", "FloatVectorProperty",
				 "EnumProperty", "PointerProperty", "CollectionProperty"):
		setattr(bpy.props, name, lambda *args, **kwargs: None)
	bpy.utils = types.SimpleNamespace()
	mathutils = types.ModuleType("mathutils")
	for name in ("Vector", "Euler", "Matrix"):
		setattr(mathutils, name, type(name, (), {}))
	sys.modules.update({"bpy": bpy, "bpy.types": bpy.types, "bpy.props": bpy.props, "mathutils": mathutils})


_install_blender_stubs()
# The add-on opens a log file in the home folder at import time; keep tests side-effect free.
with mock.patch.object(logging, "FileHandler", lambda *args, **kwargs: logging.NullHandler()):
	import SuperSkeletor  # noqa: E402,F401
