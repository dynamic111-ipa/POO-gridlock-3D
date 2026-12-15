package ma.estk.gridlock3d.model;

import ma.estk.gridlock3d.util.Constants;

/**
 * Voiture standard de longueur 2 cases.
 */
public class Car extends Vehicle {

    public Car(char id, int row, int col, Orientation orientation) {
        super(id, row, col, Constants.CAR_LENGTH, orientation);
    }

    @Override
    public Vehicle copy() {
        return new Car(getId(), getRow(), getCol(), getOrientation());
    }

    @Override
    public String getTypeLabel() {
        return "Voiture";
    }
}
