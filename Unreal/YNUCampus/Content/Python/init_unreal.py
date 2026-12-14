"""Local, transient editor menu for the YNUCampus project. No map edits on startup."""
import unreal as ue


def register_campus_menu():
    menus = ue.ToolMenus.get()
    main = menus.extend_menu("LevelEditor.MainMenu")
    campus = main.add_sub_menu("YNUCampus", "MainMenu", "YNUCampus", "云大校园",
                               "请先停止播放，选择光照或对照机位。预览不会自动保存。")

    def command(section, name, label, call):
        entry = ue.ToolMenuEntry(name="YNU_" + name, type=ue.MultiBlockType.MENU_ENTRY)
        entry.set_label(label)
        entry.set_tool_tip("在透视视口预览。光照可撤销，机位切换不会自动保存。")
        entry.set_string_command(ue.ToolMenuStringCommandType.PYTHON, "",
                                 "import campus_view as ynu_view; ynu_view." + call)
        campus.add_menu_entry(section, entry)

    command("Light", "Day", "黄金时刻", "day()")
    command("Light", "Night", "百年校庆夜景", "night()")
    labels = (("panorama", "校园全景"), ("gate", "北门中轴"), ("mingyuan", "明远楼"),
              ("wendian", "文典广场 · 人眼视角"), ("reflection", "图书馆水景"),
              ("bridge", "桥畔"), ("centennial", "校庆全景"), ("dome", "图书馆穹顶"),
              ("skyline", "校园天际线"), ("zehu", "泽湖"), ("bikes", "单车棚"),
              ("stadium", "运动场"), ("boulevard", "林荫大道"), ("library", "图书馆全景"))
    for n, (name, label) in enumerate(labels, 1):
        command("Views", name, "%02d   %s" % (n, label), "view(%r)" % name)
    menus.refresh_all_widgets()
    ue.log("[YNU menu] LevelEditor.MainMenu.YNUCampus ready (2 lighting modes, 14 views)")


register_campus_menu()
