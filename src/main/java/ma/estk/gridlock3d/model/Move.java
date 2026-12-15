package ma.estk.gridlock3d.model;

/**
 * Représente un coup atomique : un glissement continu d'un véhicule le long de son axe.
 * Règle métier : un déplacement continu de 1 à n cases compte pour 1 coup.
 */
public record Move(char vehicleId, int delta) {

    public Move {
        if (delta == 0) {
            throw new IllegalArgumentException("Le déplacement d'un coup ne peut pas être 0.");
        }
    }

    public int steps() {
        return Math.abs(delta);
    }

    public boolean isForward() {
        return delta > 0;
    }

    public Move inverted() {
        return new Move(vehicleId, -delta);
    }

    @Override
    public String toString() {
        return vehicleId + (delta > 0 ? "+" + delta : String.valueOf(delta));
    }
}
