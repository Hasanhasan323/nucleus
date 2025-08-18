# utils.py
#
# Copyright 2024 Lo
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU General Public License as published by
# the Free Software Foundation, either version 3 of the License, or
# (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later

from gi.repository import Gtk

def get_category_color(card, category: str, activatable: bool = True):
    color: str = ""

    if category == _('diatomic nonmetal') or category == _('polyatomic nonmetal'):
        color = "green"

    if category == _('alkali metal'):
        color = "red"
    elif category == _('transition metal'):
        color = "blue"
    elif category == _('noble gas'):
        color = "orange"
    elif category == _('metalloid'):
        color = "yellow"
    elif category == _('alkaline earth metal'):
        color = "purple"
    elif category == _('lanthanide'):
        color = "teal"
    elif category == _('post-transition metal'):
        color = "pink"
    elif category == _('actinide'):
        color = "slate"

    if not color == "":
        if activatable:
            card.add_css_class("suggested-action")
            card.add_css_class(color)
        else:
            card.add_css_class(f"elements-{color}")

def toSubscripted(text):
    new = ""
    for char in text:
        match char:
            case 1:
                new += "₁"
            case 2:
                new += "₂"
            case 3:
                new += "₃"
            case 4:
                new += "₄"
            case 5:
                new += "₅"
            case 6:
                new += "₆"
            case 7:
                new += "₇"
            case 8:
                new += "₈"
            case 9:
                new += "₉"
            case 0:
                new += "₀"
            case _:
                new += char
    return new


def toSuperscripted(text):
    new = ""
    for char in text:
        match char:
            case 1:
                new += "¹"
            case 2:
                new += "₂"
            case 3:
                new += "₃"
            case 4:
                new += "⁴"
            case 5:
                new += "⁵"
            case 6:
                new += "⁶"
            case 7:
                new += "⁷"
            case 8:
                new += "⁸"
            case 9:
                new += "⁹"
            case 0:
                new += "⁰"
            case _:
                new += char
    return new

