import json
import random
from PyQt5.QtWidgets import (
    QApplication,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QMainWindow,
    QMessageBox,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)
import League_board

JSON_FILE = 'json.json'


def load_leagues():
    with open(JSON_FILE, 'r', encoding='utf-8') as file:
        data = json.load(file)
    return data['leagues']


def find_league_data(league_name):
    for league in load_leagues():
        if league['name'] == league_name:
            return league
    return None


def simulate_league(league_name):
    league_data = find_league_data(league_name)
    if league_data is None:
        return [f'League not found: {league_name}']

    teams = league_data.get('teams', [])
    teams_list = [League_board.Team(name) for name in teams]

    output = [f'Simulating {league_name}', '=' * (12 + len(league_name)), '']

    if len(teams) % 2 != 0:
        teams.append(None)

    n = len(teams)
    for round_num in range(n - 1):
        output.append(f'Matchday {round_num + 1}')

        for j in range(n // 2):
            home = teams[j]
            away = teams[n - 1 - j]
            if home is None or away is None:
                continue

            score1 = random.randint(0, 7)
            score2 = random.randint(0, 7)
            output.append(f'  {home} {score1}-{score2} {away}')

            home_team = next(t for t in teams_list if t.team_name == home)
            away_team = next(t for t in teams_list if t.team_name == away)

            home_team.goals_scored += score1
            away_team.goals_scored += score2
            home_team.goals_conceded += score2
            away_team.goals_conceded += score1
            home_team.matches += 1
            away_team.matches += 1

            if score1 > score2:
                home_team.points += 3
                home_team.wins += 1
                away_team.losses += 1
            elif score2 > score1:
                away_team.points += 3
                away_team.wins += 1
                home_team.losses += 1
            else:
                home_team.points += 1
                away_team.points += 1
                home_team.draws += 1
                away_team.draws += 1

        output.append('')
        teams = [teams[0]] + [teams[-1]] + teams[1:-1]

    output.append('Final leaderboard:')
    teams_list.sort(
        key=lambda team: (team.points, team.goals_scored - team.goals_conceded),
        reverse=True,
    )

    for place, team in enumerate(teams_list, start=1):
        goal_difference = team.goals_scored - team.goals_conceded
        output.append(
            f'{place}. {team.team_name} - {team.points} pts, '
            f'W:{team.wins}, D:{team.draws}, L:{team.losses}, '
            f'GF:{team.goals_scored}, GA:{team.goals_conceded}, '
            f'GD:{goal_difference}, MP:{team.matches}'
        )

    return output


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Football League Simulator')
        self.resize(860, 680)
        self._build_ui()

    def _build_ui(self):
        main_widget = QWidget()
        main_layout = QVBoxLayout()

        header_label = QLabel('Football League Random Simulator')
        header_label.setStyleSheet('font-size: 18px; font-weight: bold;')
        main_layout.addWidget(header_label)

        selector_layout = QHBoxLayout()
        selector_label = QLabel('Choose league:')
        self.league_combo = QComboBox()
        self.league_combo.addItems([league['name'] for league in load_leagues()])
        self.simulate_button = QPushButton('Simulate Season')
        self.simulate_random_button = QPushButton('Simulate Random Season')
        ###self.simulate_random_button.setStyleSheet('background-color: #4CAF50; color: white;')
        self.simulate_button.clicked.connect(self.on_simulate)
        self.simulate_random_button.clicked.connect(self.on_simulate_random)

        selector_layout.addWidget(selector_label)
        selector_layout.addWidget(self.league_combo)
        selector_layout.addWidget(self.simulate_button)
        selector_layout.addWidget(self.simulate_random_button)
        main_layout.addLayout(selector_layout)

        self.output_text = QTextEdit()
        self.output_text.setReadOnly(True)
        self.output_text.setStyleSheet('font-family: Consolas, monospace; font-size: 11px;')
        main_layout.addWidget(self.output_text)

        main_widget.setLayout(main_layout)
        self.setCentralWidget(main_widget)

    def on_simulate(self):
        league_name = self.league_combo.currentText()
        print(f"Selected league: {league_name}")
        try:
            output_lines = simulate_league(league_name)
            self.output_text.setPlainText('\n'.join(output_lines))
        except FileNotFoundError:
            QMessageBox.critical(self, 'File missing', f'Could not find {JSON_FILE}.')
        except json.JSONDecodeError:
            QMessageBox.critical(self, 'Invalid JSON', f'Could not parse {JSON_FILE}.')
        except StopIteration:
            QMessageBox.critical(
                self,
                'Simulation error',
                'Could not resolve selected teams for the league. Verify the JSON data format.',
            )

    def on_simulate_random(self):
        leagues=load_leagues()
        League_name=random.choice([league['name'] for league in leagues])
        try:
            output_lines=simulate_league(League_name)
            self.output_text.setPlainText('\n'.join(output_lines))
        except FileNotFoundError:
            QMessageBox.critical(self, 'File missing', f'Could not find {JSON_FILE}')
        except json.JSONDecodeError:
            QMessageBox.critical(self, 'invalid JSON', f'Could not parse {JSON_FILE}')
        except StopIteration:
            QMessageBox.critical(
                self,
                'Simulation error',
                'Could not resolve selected teams for the league. Verify the JSON data format.',
            )


def main():
    app = QApplication([])
    window = MainWindow()
    window.show()
    app.exec_()


if __name__ == '__main__':
    main()
