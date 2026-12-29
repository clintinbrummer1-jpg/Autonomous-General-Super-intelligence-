import java.util.ArrayList;
import java.util.List;

class Space {
    int id;
    String tier;
    double valence;

    public Space(int id, String tier) {
        this.id = id;
        this.tier = tier;
        this.valence = 0.0;
    }

    public double calculateConsequence(double incomingKey) {
        this.valence = Math.sin(incomingKey * (id / 208.0));
        return this.valence;
    }
}

public class AstralBloomEngine {
    private List<Space> resolutionSpaces = new ArrayList<>();

    public AstralBloomEngine() {
        for (int i = 0; i < 208; i++) {
            String type = (i < 70) ? "Stem" : (i < 140) ? "Base" : "Conscious";
            resolutionSpaces.add(new Space(i, type));
        }
    }

    public void executeNeuralFlow(double seedInput) {
        double activeKey = seedInput;
        for (Space s : resolutionSpaces) {
            activeKey = s.calculateConsequence(activeKey);
            if (s.tier.equals("Conscious") && Math.abs(activeKey) < 0.1) {
                System.out.println("Entropy Alert in Space " + s.id + ": Rerouting Logic...");
            }
        }
        System.out.println("Sequence Complete. Final Algorithmic Key: " + activeKey);
    }

    public static void main(String[] args) {
        AstralBloomEngine engine = new AstralBloomEngine();
        engine.executeNeuralFlow(0.75);
    }
}
