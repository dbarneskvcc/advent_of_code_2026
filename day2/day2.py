"""Day 2 module"""


class Day2:
    """Class for solving day 2 problem"""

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

        steps = ["r", "o", "y", "g", "b", "v"]
        count = 0

        # Get the lines of input
        # line = self.file_reader.read_lines("day2/sample.txt")[0]
        line = self.file_reader.read_lines("day2/input.txt")[0]

        entries = list(line)
        # print(entries)

        current = 0
        for entry in entries:
            # print(f"Distance is: {count}")
            # print(f"On entry {entry}")
            current_steps = 0
            if entry == steps[current]:
                current_steps += 1
                current += 1
                if current % len(steps) == 0:
                    current = 0

            while entry != steps[current]:
                current_steps += 1
                current += 1
                if current % len(steps) == 0:
                    current = 0
                # print(f"Current is: {current}")
                # print(f"Count is: {count}")
            # print(f"Current steps are: {current_steps}")
            count += current_steps

        print(f"Total steps are: {count}")

    def solve_problem_2(self):
        """Solve problem 2"""

        steps = ["r", "o", "y", "g", "b", "v"]
        count = 0

        instruction_counts = {}

        # Get the lines of input
        # line = self.file_reader.read_lines("day2/sample.txt")[0]
        line = self.file_reader.read_lines("day2/input.txt")[0]

        entries = list(line)
        # print(entries)

        for entry in entries:
            if entry not in instruction_counts:
                instruction_counts[entry] = 0
            instruction_counts[entry] += 1

        print(instruction_counts)

        entries = (
            "r" * instruction_counts["r"]
            + "v" * instruction_counts["v"]
            + "b" * instruction_counts["b"]
            + "g" * instruction_counts["g"]
            # + "y" * instruction_counts["y"]
            + "o" * instruction_counts["o"]
        )
        print(entries)

        current = 0
        for entry in entries:
            # print(f"Distance is: {count}")
            # print(f"On entry {entry}")
            current_steps = 0
            if entry == steps[current]:
                current_steps += 1
                current += 1
                if current % len(steps) == 0:
                    current = 0

            while entry != steps[current]:
                current_steps += 1
                current += 1
                if current % len(steps) == 0:
                    current = 0
                # print(f"Current is: {current}")
                # print(f"Count is: {count}")
            # print(f"Current steps are: {current_steps}")
            count += current_steps

        print(f"Total steps are: {count}")
