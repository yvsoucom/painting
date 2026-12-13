# SPDX-License-Identifier: MIT
# Copyright (c) 2025-2026 Lican Huang

"""Layer 3: specialized interpretation and implementation."""
from .svg import InterpretationResult, SvgInterpreter, render_svg
from .scene_graph import SceneGraphInterpreter
from .registry import (
    CapabilityCompatibilityError,
    CapabilityNotFoundError,
    CapabilityRegistry,
    CapabilityRegistryError,
)
from .coordinator import MultiResourceCoordinator
from .svg_v0_2 import BrushStrokeSvgInterpreter

__all__ = [
    "InterpretationResult", "SvgInterpreter", "render_svg", "SceneGraphInterpreter",
    "CapabilityRegistry", "CapabilityRegistryError", "CapabilityNotFoundError",
    "CapabilityCompatibilityError", "MultiResourceCoordinator", "BrushStrokeSvgInterpreter",
]
