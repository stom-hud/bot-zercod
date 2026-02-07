# -*- coding: utf-8 -*-
"""
Пакет для работы с базой данных.
Используется модуль db с функциями для задач.
"""
from database.db import (
    init_db,
    add_task,
    get_all_tasks,
)

__all__ = ["init_db", "add_task", "get_all_tasks"]
