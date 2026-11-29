# ruff: noqa: E501
"""Materials for the game's shared tree models.

The tree models under /assets/meshes/foliage/trees_library ask for these material names, but no
shared file defines them: each stock map defines them itself (art/shapes/trees/**). A map that
uses the models must do the same, or the trees show up without bark and leaves. The texture
files are the game's own shared ones under /assets/materials, present in every install; only
their paths are written here. Checked against BeamNG.drive 0.40.6 (east_coast_usa).
"""

from __future__ import annotations

from typing import Any

# name the model asks for -> texture paths, alpha cut-off for leaves (None = solid), two-sided
TREE_MATERIALS: dict[str, dict[str, Any]] = {
    "Birch_Bark_01": {
        "alpha_ref": None,
        "double_sided": False,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/birch/t_birch_bark/t_birch_bark_ao.data.png",
            "baseColorMap": "/assets/materials/tree/birch/t_birch_bark/t_birch_bark_b.color.png",
            "normalMap": "/assets/materials/tree/birch/t_birch_bark/t_birch_bark_nm.normal.png",
            "roughnessMap": "/assets/materials/tree/birch/t_birch_bark/t_birch_bark_r.data.png",
        },
    },
    "Birch_Branch_01": {
        "alpha_ref": 60,
        "double_sided": True,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/birch/t_birch_branch/t_birch_branch_ao.data.png",
            "baseColorMap": "/assets/materials/tree/birch/t_birch_branch/t_birch_branch_b.color.png",
            "normalMap": "/assets/materials/tree/birch/t_birch_branch/t_birch_branch_nm.normal.png",
            "opacityMap": "/assets/materials/tree/birch/t_birch_branch/t_birch_branch_o.data.png",
            "roughnessMap": "/assets/materials/tree/birch/t_birch_branch/t_birch_branch_r.data.png",
        },
    },
    "Moss_01": {
        "alpha_ref": 139,
        "double_sided": True,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/oak/t_moss/t_moss_ao.data.png",
            "baseColorMap": "/assets/materials/tree/oak/t_moss/t_moss_b.color.png",
            "normalMap": "/assets/materials/tree/oak/t_moss/t_moss_nm.normal.png",
            "opacityMap": "/assets/materials/tree/oak/t_moss/t_moss_o.data.png",
            "roughnessMap": "/assets/materials/tree/oak/t_moss/t_moss_r.data.png",
        },
    },
    "Oak_bark_01": {
        "alpha_ref": None,
        "double_sided": False,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/oak/t_oak_bark/t_oak_bark_ao.data.png",
            "baseColorMap": "/assets/materials/tree/oak/t_oak_bark/t_oak_bark_b.color.png",
            "normalMap": "/assets/materials/tree/oak/t_oak_bark/t_oak_bark_nm.normal.png",
            "roughnessMap": "/assets/materials/tree/oak/t_oak_bark/t_oak_bark_r.data.png",
        },
    },
    "Oak_branch_01": {
        "alpha_ref": 50,
        "double_sided": True,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/oak/t_oak_branch_01/t_oak_branch_ao.data.png",
            "baseColorMap": "/assets/materials/tree/oak/t_oak_branch_01/t_oak_branch_b.color.png",
            "normalMap": "/assets/materials/tree/oak/t_oak_branch_01/t_oak_branch_nm.normal.png",
            "opacityMap": "/assets/materials/tree/oak/t_oak_branch_01/t_oak_branch_o.data.png",
            "roughnessMap": "/assets/materials/tree/oak/t_oak_branch_01/t_oak_branch_r.data.png",
        },
    },
    "Oak_branch_02": {
        "alpha_ref": 75,
        "double_sided": True,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/oak/t_oak_branch_02/t_oak_branch_02_ao.data.png",
            "baseColorMap": "/assets/materials/tree/oak/t_oak_branch_02/t_oak_branch_02_b.color.png",
            "normalMap": "/assets/materials/tree/oak/t_oak_branch_02/t_oak_branch_02_nm.normal.png",
            "opacityMap": "/assets/materials/tree/oak/t_oak_branch_02/t_oak_branch_02_o.data.png",
            "roughnessMap": "/assets/materials/tree/oak/t_oak_branch_02/t_oak_branch_02_r.data.png",
        },
    },
    "beech_branch_01": {
        "alpha_ref": 75,
        "double_sided": True,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/beech/t_beech_branch_01/t_beech_branch_ao.data.png",
            "baseColorMap": "/assets/materials/tree/beech/t_beech_branch_01/t_beech_branch_b.color.png",
            "normalMap": "/assets/materials/tree/beech/t_beech_branch_01/t_beech_branch_nm.normal.png",
            "opacityMap": "/assets/materials/tree/beech/t_beech_branch_01/t_beech_branch_o.data.png",
            "roughnessMap": "/assets/materials/tree/beech/t_beech_branch_01/t_beech_branch_r.data.png",
        },
    },
    "beech_trunk": {
        "alpha_ref": 10,
        "double_sided": False,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/beech/t_beech_trunk/t_beech_bark_ao.data.png",
            "baseColorMap": "/assets/materials/tree/beech/t_beech_trunk/t_beech_bark_b.color.png",
            "normalMap": "/assets/materials/tree/beech/t_beech_trunk/t_beech_bark_nm.normal.png",
            "roughnessMap": "/assets/materials/tree/beech/t_beech_trunk/t_beech_bark_r.data.png",
        },
    },
    "generibush_leaves": {
        "alpha_ref": 84,
        "double_sided": True,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/foliage/bush/t_generibush_leaves/t_generic_bush_ao.data.png",
            "baseColorMap": "/assets/materials/foliage/bush/t_generibush_leaves/t_generic_bush_b.color.png",
            "normalMap": "/assets/materials/foliage/bush/t_generibush_leaves/t_generic_bush_nm.normal.png",
            "opacityMap": "/assets/materials/foliage/bush/t_generibush_leaves/t_generic_bush_o.data.png",
            "roughnessMap": "/assets/materials/foliage/bush/t_generibush_leaves/t_generic_bush_r.data.png",
        },
    },
    "m_ind_beech_blocker": {
        "alpha_ref": 90,
        "double_sided": True,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/beech/t_beech_blocker/t_beech_blocker_ao.data.png",
            "baseColorMap": "/assets/materials/tree/beech/t_beech_blocker/t_beech_blocker_b.color.png",
            "normalMap": "/assets/materials/tree/beech/t_beech_blocker/t_beech_blocker_nm.normal.png",
            "opacityMap": "/assets/materials/tree/beech/t_beech_blocker/t_beech_blocker_o.data.png",
            "roughnessMap": "/assets/materials/tree/beech/t_beech_blocker/t_beech_blocker_r.data.png",
        },
    },
    "m_ind_beech_leaves": {
        "alpha_ref": 105,
        "double_sided": True,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/beech/t_beech_leaves/t_beech_leaves_ao.data.png",
            "baseColorMap": "/assets/materials/tree/beech/t_beech_leaves/t_beech_leaves_b.color.png",
            "normalMap": "/assets/materials/tree/beech/t_beech_leaves/t_beech_leaves_nm.normal.png",
            "opacityMap": "/assets/materials/tree/beech/t_beech_leaves/t_beech_leaves_o.data.png",
            "roughnessMap": "/assets/materials/tree/beech/t_beech_leaves/t_beech_leaves_r.data.png",
        },
    },
    "m_ind_birch_leaves_01": {
        "alpha_ref": 100,
        "double_sided": True,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/birch/t_birch_leaves/t_birch_leaves_ao.data.png",
            "baseColorMap": "/assets/materials/tree/birch/t_birch_leaves/t_birch_leaves_b.color.png",
            "normalMap": "/assets/materials/tree/birch/t_birch_leaves/t_birch_leaves_nm.normal.png",
            "opacityMap": "/assets/materials/tree/birch/t_birch_leaves/t_birch_leaves_o.data.png",
            "roughnessMap": "/assets/materials/tree/birch/t_birch_leaves/t_birch_leaves_r.data.png",
        },
    },
    "m_oak_leaves_01": {
        "alpha_ref": 120,
        "double_sided": True,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/oak/t_oak_leaves_01/t_oak_leaves_ao.data.png",
            "baseColorMap": "/assets/materials/tree/oak/t_oak_leaves_02/t_oak_leaves_02_b.color.png",
            "normalMap": "/assets/materials/tree/oak/t_oak_leaves_01/t_oak_leaves_nm.normal.png",
            "opacityMap": "/assets/materials/tree/oak/t_oak_leaves_01/t_oak_leaves_o.data.png",
            "roughnessMap": "/assets/materials/tree/oak/t_oak_leaves_01/t_oak_leaves_r.data.png",
        },
    },
    "m_oak_leaves_02": {
        "alpha_ref": 90,
        "double_sided": True,
        "maps": {
            "ambientOcclusionMap": "/assets/materials/tree/oak/t_oak_leaves_01/t_oak_leaves_ao.data.png",
            "baseColorMap": "/assets/materials/tree/oak/t_oak_leaves_03/t_oak_leaves_03_b.color.png",
            "normalMap": "/assets/materials/tree/oak/t_oak_leaves_01/t_oak_leaves_nm.normal.png",
            "opacityMap": "/assets/materials/tree/oak/t_oak_leaves_01/t_oak_leaves_o.data.png",
            "roughnessMap": "/assets/materials/tree/oak/t_oak_leaves_01/t_oak_leaves_r.data.png",
        },
    },
}

# named by the tree models for collision only: no picture, just "this is foliage"
FOLIAGE_GROUND = {"leaves_strong": 0.3, "leaves_thin": 0.8}
