package ma.estk.gridlock3d.io;

import ma.estk.gridlock3d.model.Board;
import ma.estk.gridlock3d.model.Level;
import ma.estk.gridlock3d.solver.BfsSolver;
import ma.estk.gridlock3d.solver.Solution;
import ma.estk.gridlock3d.solver.Solver;

import java.util.Optional;

/**
 * Validateur structurel et logique des niveaux : refuse tout niveau non résoluble
 * et calcule son nombre de coups optimal via le BFS.
 */
public final class LevelValidator {

    private static final Solver SOLVER = new BfsSolver();

    private LevelValidator() {}

    /**
     * Vérifie qu'un plateau est valide et résoluble, puis retourne le nombre optimal de coups.
     *
     * @throws LevelFormatException si le niveau est impossible ou invalide
     */
    public static int validateSolvable(Board board) throws LevelFormatException {
        if (board == null || board.getTargetCar() == null) {
            throw new LevelFormatException("Le plateau doit contenir une voiture cible rouge 'R'.");
        }
        Optional<Solution> solution = SOLVER.solve(board);
        if (solution.isEmpty()) {
            throw new LevelFormatException("Niveau impossible : aucune solution trouvée par le solveur BFS.");
        }
        return solution.get().optimalMoves();
    }

    /**
     * Valide un niveau complet et retourne une copie enrichie avec {@code optimalMoves}.
     */
    public static Level validateAndComputeOptimal(Level level) throws LevelFormatException {
        int optimal = validateSolvable(level.getInitialBoard());
        return level.withOptimalMoves(optimal);
    }
}
