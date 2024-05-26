from django.urls import path
from src.sudoku.views import GetNewSudokuView

urlpatterns = [
    path('new_sudoku/', GetNewSudokuView.as_view()),
]