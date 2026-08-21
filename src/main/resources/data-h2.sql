INSERT INTO resource(resource_name,resource_type,gpu_model,gpu_count,gpu_memory,cpu_cores,memory_gb,storage_gb,cuda_version,framework,location,description,total_capacity,available_capacity,status,owner_lab,version,deleted) VALUES
('NVIDIA A100 80GB Node','GPU','A100',1,80,32,256,2048,'12.2','PyTorch,TensorFlow','GPU Cluster A','Large-model training node',1,1,'ONLINE','AI Systems Lab',0,0),
('RTX 4090 Workstation','WORKSTATION','RTX 4090',1,24,24,128,4096,'12.1','PyTorch,TensorFlow','Room 403','Cost-effective vision training',1,1,'ONLINE','Computer Vision Lab',0,0),
('4x RTX 3090 GPU Server','GPU_SERVER','RTX 3090',4,24,64,512,8192,'11.8','PyTorch','Data Center B','Multi-GPU training server',4,4,'ONLINE','NLP Lab',0,0),
('512GB Memory Computing Node','CPU_SERVER',NULL,0,0,96,512,4096,NULL,'Java,C++,Python','HPC Cluster','Graph and in-memory database workloads',2,2,'ONLINE','Systems Lab',0,0),
('NAS Dataset Storage','STORAGE',NULL,0,0,16,64,102400,NULL,'NFS,S3','Data Center A','Shared research dataset storage',100,100,'ONLINE','Data Platform Lab',0,0);
