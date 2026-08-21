package com.labshare; import com.labshare.dto.TaskRequirement; import org.junit.jupiter.api.Test; import java.util.List; import static org.assertj.core.api.Assertions.assertThat;
class RecommendationTest { @Test void requirementCarriesPreferredModels(){var r=new TaskRequirement("VISION","PyTorch",24,1,0,0,4,List.of("RTX 4090"));assertThat(r.preferredGpuModels()).containsExactly("RTX 4090");} }
