from rest_framework.response import Response
from rest_framework import status
from rest_framework.views import APIView

from src.sudoku.services import generate_sudoku


class GetNewSudokuView(APIView):

    def get(self, request):
        try:
            puzzle, solution = generate_sudoku()
            puzzle = [[0 if cell is None else cell for cell in row] for row in puzzle]

            data = {'puzzle': puzzle, 'solution': solution}
            return Response(data, status=status.HTTP_200_OK)
        except Exception as e:
            return Response({'message': str(e)}, status=status.HTTP_400_BAD_REQUEST)

