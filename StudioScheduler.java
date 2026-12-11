package ru.mirea.designstudio;

import java.util.*;

public class StudioScheduler {
    private final List<Designer> designers = new ArrayList<>();
    private final List<String> allocationLog = new ArrayList<>();

    public void registerDesigner(Designer designer) {
        designers.add(designer);
    }

    public Optional<Designer> allocateProject(DesignProject project) {
        double requiredHours = project.calculateHours();
        Optional<Designer> candidate = designers.stream()
                .filter(d -> d.getSpecialization().equals(project.getSpecialization()))
                .filter(d -> d.canTake(requiredHours))
                .min(Comparator.comparingDouble(Designer::getLoadRatio));

        if (candidate.isPresent()) {
            Designer chosen = candidate.get();
            chosen.assignHours(requiredHours);
            allocationLog.add(project.getSummary() + " -> Исполнитель: " + chosen.getFullName()
                    + String.format(" (загрузка: %.1f%%)", chosen.getLoadRatio() * 100));
        } else {
            allocationLog.add(project.getSummary() + " -> СТАТУС: Требуется аутсорсинг");
        }
        return candidate;
    }

    public String generateReport() {
        return String.join(System.lineSeparator(), allocationLog);
    }
}