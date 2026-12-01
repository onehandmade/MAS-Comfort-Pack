# No Scares - a Monika After Story submod (V2)
#
# Turns off the scary content in MAS (written against MAS 0.12.x, Ren'Py 6 /
# Python 2). It does NOT edit any MAS file; it only sets MAS's own flags and
# locks MAS's own scary events each time MAS starts.
#
# Every part has its own switch on the "Submods" page of the game menu:
#   - jump scares inside the scary stories
#   - the Sayori / Yuri / Natsuki name scares
#   - the glitch greeting and the ghost greeting (the ghost one force-quits)
#   - the scary stories themselves
#   - the random "Horror genre" topic
# Changes apply the next time MAS starts.

init -990 python in mas_submod_utils:
    Submod(
        author="Dani",
        name="No Scares",
        description="Turns off jump scares, glitch/ghost greetings, name scares and scary stories.",
        version="2.0.0",
        settings_pane="noscares_settings_pane"
    )

screen noscares_settings_pane():
    vbox:
        xfill True
        xmaximum 1000
        style_prefix "check"

        textbutton _("Turn off jump scares in the scary stories"):
            action ToggleField(persistent, "_noscares_jump_scares", True, False)

        textbutton _("Turn off the name scares (Sayori / Yuri / Natsuki)"):
            action ToggleField(persistent, "_noscares_name_scares", True, False)

        textbutton _("Turn off the glitch and ghost greetings"):
            action ToggleField(persistent, "_noscares_greetings", True, False)

        textbutton _("Hide the scary stories"):
            action ToggleField(persistent, "_noscares_stories", True, False)

        textbutton _("Stop the random horror topic"):
            action ToggleField(persistent, "_noscares_horror_topic", True, False)

        text _("Changes apply the next time you start the game.") style "main_menu_version"

init -400 python:
    # first-run defaults for the menu switches (None = never set)
    for _noscares_key in (
        "_noscares_jump_scares",
        "_noscares_name_scares",
        "_noscares_greetings",
        "_noscares_stories",
        "_noscares_horror_topic"
    ):
        if getattr(persistent, _noscares_key) is None:
            setattr(persistent, _noscares_key, True)

init 999 python:

    def _noscares_apply():
        p = persistent

        # 1) jump scares in stories (MAS only fires them when these allow it)
        if p._noscares_jump_scares:
            p._mas_pm_likes_spoops = False
            store.mas_full_scares = False

        # 2) name scares - remember the player's own choice so it can be restored
        if p._noscares_name_scares:
            if p._noscares_prev_eggs is None:
                p._noscares_prev_eggs = bool(p._mas_disable_eggs)
            p._mas_disable_eggs = True
        elif p._noscares_prev_eggs is not None:
            p._mas_disable_eggs = p._noscares_prev_eggs
            p._noscares_prev_eggs = None

        # 3) glitch / ghost greetings - only unlock again what we locked
        if p._noscares_greetings:
            locked = list(p._noscares_locked_greetings or [])
            for _lbl in ("greeting_glitch", "greeting_ghost"):
                if mas_getEVLPropValue(_lbl, "unlocked", False):
                    mas_lockEVL(_lbl, "GRE")
                    if _lbl not in locked:
                        locked.append(_lbl)
            p._noscares_locked_greetings = locked
        elif p._noscares_locked_greetings:
            for _lbl in p._noscares_locked_greetings:
                mas_unlockEVL(_lbl, "GRE")
            p._noscares_locked_greetings = []

        # 4) scary stories - only unlock again what we locked
        if p._noscares_stories:
            locked = list(p._noscares_locked_stories or [])
            for _lbl, _ev in store.mas_stories.story_database.iteritems():
                _cat = getattr(_ev, "category", None)
                if _cat and store.mas_stories.TYPE_SCARY in _cat and _ev.unlocked:
                    mas_lockEVL(_lbl, "STY")
                    if _lbl not in locked:
                        locked.append(_lbl)
            p._noscares_locked_stories = locked
        elif p._noscares_locked_stories:
            for _lbl in p._noscares_locked_stories:
                mas_unlockEVL(_lbl, "STY")
            p._noscares_locked_stories = []

        # 5) stop Monika randomly bringing up the horror topic
        if p._noscares_horror_topic:
            mas_hideEVL("monika_horror", "EVE", derandom=True)

    # runs every time MAS (re)starts its main loop, so anything MAS
    # unlocks later (e.g. holiday content) gets locked again
    @store.mas_submod_utils.functionplugin("ch30_reset", priority=900)
    def _noscares_reset():
        _noscares_apply()
