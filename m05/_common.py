"""Shared helpers for the LowkeyLearn Pygame projects.

Set LOW_KEY_LEARNING_SMOKE_FRAMES=N to auto-quit after N frames (used by automated smoke tests).
"""
import os

PALETTE = {
    "bg": (15, 12, 29), "card": (30, 25, 54), "text": (242, 239, 255), "muted": (169, 163, 199),
    "accent": (167, 139, 250), "accent2": (56, 189, 248), "warn": (251, 191, 36), "bad": (249, 115, 22),
}


def smoke_frames():
    value = os.environ.get("LOW_KEY_LEARNING_SMOKE_FRAMES")
    return int(value) if value else None
