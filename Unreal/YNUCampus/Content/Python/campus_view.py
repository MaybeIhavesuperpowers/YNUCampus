"""校园视口。视点与目标以文典广场为原点，采用东、北、上的米制坐标。"""
from math import atan2, degrees, hypot

import unreal as ue

VIEWS = {
    "panorama": ((-414, -427, 430.37), (192, -79, 5)),
    "gate": ((253.8457, 671.5527, -.9), (362.7286, 326.4264, 29)),
    "mingyuan": ((306.4944, 454.312, 46), (360.5672, 333.0844, 31)),
    "wendian": ((15.6826, 5.7433, 6.35), (100.5483, 25.3581, 16)),
    "reflection": ((292.1517, -382.8027, 13.425), (329.2518, -225.5005, 14)),
    "bridge": ((-201.4188, 483.6091, -8.1865), (-122, 391, -4.5)),
    "centennial": ((-130.2595, -56.969, 204), (22.023, -4.4709, 3)),
    "dome": ((451, -442, 126), (323, -215, 28)),
    "skyline": ((-189, -96, 194), (208, -108, 10)),
    "zehu": ((-114, 513, 7), (-179.5, 460, -7.45)),
    "bikes": ((592.6, -384, 22.1725), (597.32, -374.45, 21.80)),
    "stadium": ((118, -468, 133), (308, -644, -4)),
    "boulevard": ((296.9236, 519.4203, 7.51), (363.087, 331.7997, 31)),
    "library": ((365, -546, 102), (325, -260, 26)),
}


def _pose(name):
    key = str(name).strip().lower()
    if key.isdecimal() and 1 <= int(key) <= len(VIEWS):
        key = tuple(VIEWS)[int(key)-1]
    if key not in VIEWS:
        raise ValueError("机位请用 1 至 14 或 " + ", ".join(VIEWS))
    (x, y, z), (tx, ty, tz) = VIEWS[key]
    dx, dy, dz = tx-x, y-ty, tz-z
    return (ue.Vector(100*x, -100*y, 100*z),
            ue.Rotator(pitch=degrees(atan2(dz, hypot(dx, dy))), yaw=degrees(atan2(dy, dx))))


_GLOW = frozenset((
    "MI_YNU_Window_Interior", "MI_YNU_Dome_Blue", "MI_YNU_Centennial_Gold",
    "M_YNU_Street_AmberLens", "M_YNU_Street_CanopyDiffuser", "M_YNU_Street_FloodLens"
))


def _actors(level):
    current = level.get_current_level()
    subsystem = ue.get_editor_subsystem(ue.EditorActorSubsystem)
    return [(a, tags) for a in subsystem.get_all_level_actors()
            if a.get_level() == current
            and "YNU_Campus_Auto_v1" in (tags := set(map(str, a.get_editor_property("tags"))))]


def _lighting(actors, use_night):
    """Resolve the material set before beginning the undo transaction."""
    materials = {}
    changes = []
    for actor, tags in actors:
        if "YNU_Mesh" not in tags:
            continue
        for component in actor.get_components_by_class(ue.StaticMeshComponent):
            mesh = component.get_editor_property("static_mesh")
            if not mesh or "/GLB/" not in mesh.get_path_name():
                continue
            root = mesh.get_path_name().split("/GLB/")[0] + "/Materials/"
            for index, slot in enumerate(mesh.get_editor_property("static_materials")):
                name = str(slot.get_editor_property("material_slot_name"))
                if name not in _GLOW:
                    continue
                path = root + ("Night_02/" + name + "_Night" if use_night else name)
                if path not in materials:
                    material = ue.EditorAssetLibrary.load_asset(path)
                    if not material:
                        raise RuntimeError("缺少材质 " + path)
                    materials[path] = material
                changes.append((component, index, materials[path]))

    with ue.ScopedEditorTransaction("百年校庆夜景" if use_night else "黄金时刻"):
        for actor, tags in actors:
            if "YNU_Horizon" in tags:
                fog = actor.root_component
                fog.modify()
                color = (.0015, .0032, .009) if use_night else (.85, .91, .98)
                fog.set_fog_inscattering_color(ue.LinearColor(*color, 1.))
            if not tags.intersection({"YNU_Day", "YNU_Night"}):
                continue
            show = ("YNU_Night" if use_night else "YNU_Day") in tags
            actor.modify()
            actor.set_actor_hidden_in_game(not show)
            actor.set_is_temporarily_hidden_in_editor(not show)
            actor.root_component.modify()
            actor.root_component.set_visibility(show, True)
        for component, index, material in changes:
            component.modify()
            component.set_material(index, material)


def _preview(name=None, use_night=None):
    editor = ue.get_editor_subsystem(ue.UnrealEditorSubsystem)
    level = ue.get_editor_subsystem(ue.LevelEditorSubsystem)
    if level.is_in_play_in_editor():
        raise RuntimeError("请先停止播放。")
    actors = _actors(level)
    if not actors:
        raise RuntimeError("请打开校园关卡 /Game/Maps/YNUCampus。")
    pose = _pose(name) if name is not None else None
    if pose and (level.get_pilot_level_actor() or editor.get_level_viewport_camera_info() is None):
        raise RuntimeError("请使用透视视口并退出 Pilot 模式。")
    if use_night is not None:
        _lighting(actors, use_night)
    if pose:
        editor.set_level_viewport_camera_info(*pose)
    level.editor_invalidate_viewports()


def view(name="panorama"):
    _preview(name)


def day(name=None):
    _preview(name, False)


def night(name=None):
    _preview(name, True)
