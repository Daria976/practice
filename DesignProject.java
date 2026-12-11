package ru.mirea.designstudio;

public interface CostCalculable {
    double calculateHours();
    double calculateTotalCost();
    String getSummary();
}

public abstract class DesignProject implements CostCalculable {
    protected final String projectId;
    protected final String clientName;
    protected final String specialization;
    protected final double baseHours;
    protected final double hourlyRate;
    protected final double urgencyMultiplier;

    public DesignProject(String projectId, String clientName, String specialization,
                         double baseHours, double hourlyRate, double urgencyMultiplier) {
        if (baseHours <= 0 || hourlyRate <= 0) {
            throw new IllegalArgumentException("Базовые часы и ставка должны быть положительными");
        }
        this.projectId = projectId;
        this.clientName = clientName;
        this.specialization = specialization;
        this.baseHours = baseHours;
        this.hourlyRate = hourlyRate;
        this.urgencyMultiplier = urgencyMultiplier;
    }

    public abstract double getComplexityFactor();

    @Override
    public double calculateTotalCost() {
        return Math.round(calculateHours() * hourlyRate * urgencyMultiplier * 100.0) / 100.0;
    }

    public String getSpecialization() { return specialization; }

    @Override
    public String getSummary() {
        return String.format("[%s] Клиент: %s | Тип: %s | Часы: %.2f | Смета: %.2f руб.",
                projectId, clientName, specialization, calculateHours(), calculateTotalCost());
    }
}