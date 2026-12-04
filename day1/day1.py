"""Day 1 module"""


class Day1:
    """Class for solving day 1 problem"""

    def __init__(self, ui, file_reader):
        """Constructor"""
        self.ui = ui
        self.file_reader = file_reader

    def run(self):
        """Run method"""
        choice = self.ui.display_problem_menu_and_get_response()
        while choice != self.ui.MAX_PROBLEM_MENU_CHOICES:
            if choice == 1:
                # Do Problem 1
                self.solve_problem_1()
            elif choice == 2:
                # Do Problem 2
                self.solve_problem_2()

            choice = self.ui.display_problem_menu_and_get_response()

    def solve_problem_1(self):
        """Solve problem 1"""

        counts = {}

        # Get the lines of input
        # lines = self.file_reader.read_lines("day1/sample.txt")
        lines = self.file_reader.read_lines("day1/input.txt")

        for entry in lines:
            num = entry.strip()

            if num not in counts:
                counts[num] = 0
            counts[num] += 1

        sorted_counts = dict(
            sorted(counts.items(), key=lambda item: item[1], reverse=True)
        )
        total = (
            int(list(sorted_counts.keys())[0])
            * int(list(sorted_counts.keys())[1])
            * int(list(sorted_counts.keys())[2])
        )
        print(total)

    def solve_problem_2(self):
        """Solve problem 2"""

        counts = {}

        # Get the lines of input
        # lines = self.file_reader.read_lines("day1/sample.txt")
        lines = self.file_reader.read_lines("day1/input.txt")

        for entry in lines:
            num = entry.strip()

            if num not in counts:
                counts[num] = 0
            counts[num] += 1

        sorted_counts = dict(sorted(counts.items(), key=lambda item: item[1]))
        total = (
            int(list(sorted_counts.keys())[0])
            * int(list(sorted_counts.keys())[1])
            * int(list(sorted_counts.keys())[2])
        )
        print(total)
