package ma.estk.gridlock3d.solver;

import ma.estk.gridlock3d.model.Board;

import java.util.Optional;

/**
 * Contrat d'un solveur de plateau Gridlock 3D.
 */
public interface Solver {

    /**
     * Recherche une suite de coups menant à la résolution du plateau.
     *
     * @param board état initial du plateau
     * @return solution optimale si le niveau est résoluble, sinon {@link Optional#empty()}
     */
    Optional<Solution> solve(Board board);
}
