package ma.estk.gridlock3d.model;

import ma.estk.gridlock3d.util.Constants;

/**
 * Camion de longueur 3 cases.
 */
public class Truck extends Vehicle {

    public Truck(char id, int row, int col, Orientation orientation) {
        super(id, row, col, Constants.TRUCK_LENGTH, orientation);
    }

    @Override
    public Vehicle copy() {
        return new Truck(getId(), getRow(), getCol(), getOrientation());
    }

    @Override
    public String getTypeLabel() {
        return "Camion";
    }
}
