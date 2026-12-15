package ma.estk.gridlock3d.model;

import ma.estk.gridlock3d.util.Constants;

/**
 * Voiture cible rouge ('R'), horizontale sur la ligne de sortie (ligne 2).
 */
public class TargetCar extends Vehicle {

    public TargetCar(int row, int col) {
        super(Constants.TARGET_ID, row, col, Constants.CAR_LENGTH, Orientation.HORIZONTAL);
    }

    @Override
    public boolean isTarget() {
        return true;
    }

    @Override
    public Vehicle copy() {
        return new TargetCar(getRow(), getCol());
    }

    @Override
    public String getTypeLabel() {
        return "Voiture cible";
    }
}
