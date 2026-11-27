# Harness run 20261121T220022Z-v99n-52ac

- Task: refresh
- Variant: v99n-text-staging
- Data tag: data-10m-v1
- Targets: PPU
- Expected commit: {"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"}
- Notebook run: 4c4a3aab-4670-4cec-bdf4-dfb55f5e34de
- Refresh parallelism requested: 6

**Stopped before finishing:**

```
unexpected error: OperationException: The '<eupi>0AB12269-4584-4FD1-8611-C3E0884A332F</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: 26749da9-eef2-4864-a579-99af51621892
Date (UTC): 11/21/2026 11:40:55 PM

   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.SendExecuteAndReadResponse(ImpactDetailCollection impacts, Boolean expectEmptyResults, Boolean throwIfError)
   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.Delete(IMajorObject obj, ImpactDetailCollection impact, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.Core.Server.Delete(IMajorObject obj, ImpactDetailCollection impactResult, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.MajorObject.DropPrivate(DropOptions options, XmlaWarningCollection warnings, ImpactDetailCollection impactResult, Boolean analyzeImpactOnly)
   at Microsoft.AnalysisServices.MajorObject.Drop(DropOptions options)
   at Microsoft.Fabric.SemanticLink.TraceCollector.Drop()
   at System.RuntimeMethodHandle.InvokeMethod(Object target, Void** arguments, Signature sig, Boolean isConstructor)
   at System.Reflection.MethodBaseInvoker.InvokeWithNoArgs(Object obj, BindingFlags invokeAttr)

Traceback (most recent call last):
  File "/tmp/ipykernel_5988/2204750870.py", line 80, in <module>
    ref, logs = traced_refresh(cap, dataset_id)
                ~~~~~~~~~~~~~~^^^^^^^^^^^^^^^^^
  File "/tmp/ipykernel_5988/3657604205.py", line 169, in traced_refresh
    with trace:
         ^^^^^
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/sempy/fabric/_trace/_trace.py", line 67, in __exit__
    self.drop()
    ~~~~~~~~~^^
  File "/home/trusted-service-user/cluster-env/trident_env/lib/python3.13/site-packages/sempy/fabric/_trace/_trace.py", line 232, in drop
    self._trace_collector.Drop()
    ~~~~~~~~~~~~~~~~~~~~~~~~~~^^
Microsoft.AnalysisServices.OperationException: The '<eupi>0AB12269-4584-4FD1-8611-C3E0884A332F</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: 26749da9-eef2-4864-a579-99af51621892
Date (UTC): 11/21/2026 11:40:55 PM

   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.SendExecuteAndReadResponse(ImpactDetailCollection impacts, Boolean expectEmptyResults, Boolean throwIfError)
   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.Delete(IMajorObject obj, ImpactDetailCollection impact, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.Core.Server.Delete(IMajorObject obj, ImpactDetailCollection impactResult, Boolean ignoreFailures)
   at Microsoft.AnalysisServices.MajorObject.DropPrivate(DropOptions options, XmlaWarningCollection warnings, ImpactDetailCollection impactResult, Boolean analyzeImpactOnly)
   at Microsoft.AnalysisServices.MajorObject.Drop(DropOptions options)
   at Microsoft.Fabric.SemanticLink.TraceCollector.Drop()
   at System.RuntimeMethodHandle.InvokeMethod(Object target, Void** arguments, Signature sig, Boolean isConstructor)
   at System.Reflection.MethodBaseInvoker.InvokeWithNoArgs(Object obj, BindingFlags invokeAttr)

```

## Log

```
2026-11-21T22:02:49Z run 20261121T220022Z-v99n-52ac: variant=v99n-text-staging data_tag=data-10m-v1 source_type=parquet targets=['PPU'] expected_commit={"main": "8b845aa52fcb3973f24a903d2824869c65e9e75b"} pipeline_run=52ac0455-e4d5-40c3-928d-8ecb10921f50
2026-11-21T22:02:59Z PPU: workspace already at 8b845aa52fcb3973f24a903d2824869c65e9e75b
2026-11-21T22:03:01Z PPU: v99n-text-staging is b50ca483-f3ad-48d4-bf77-74585e534ddb, DataTag reads back data-10m-v1, SourceType parquet
2026-11-21T22:03:27Z PPU: model size in memory before the refresh: 971.6 MB
2026-11-21T22:03:30Z PPU: trace started (full)
2026-11-21T22:03:30Z PPU: refresh started, request a3cfe7a1-2497-4894-a4fb-d5623251dfb0
2026-11-21T23:40:25Z PPU: refresh refreshed (Completed) 
2026-11-21T23:40:56Z STOPPED: OperationException: The '<eupi>0AB12269-4584-4FD1-8611-C3E0884A332F</eupi>' session ID cannot be found. Either the session does not exist or it has already expired.

Technical Details:
RootActivityId: 26749da9-eef2-4864-a579-99af51621892
Date (UTC): 11/21/2026 11:40:55 PM

   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.SendExecuteAndReadResponse(ImpactDetailCollection impacts, Boolean expectEmptyResults, Boolean throwIfError)
   at Microsoft.AnalysisServices.Core.AnalysisServicesClient.Delete(IMajorOb
```
