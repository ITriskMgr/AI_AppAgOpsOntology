# Connection hooks to CRGO

AAO is standalone. Nothing in CRGO is changed and there is no bridge file (owner decision, round 3). The hooks below are where a bridge could attach later. They are proposals, **not verified against the current CRGO**.

| Hook | AAO side | CRGO side (to confirm) |
|---|---|---|
| 1 | `ai_delivery:Agent`, `AgentInstance`, `AIApplication` | an information asset or system under assessment |
| 2 | `AutonomyLevel`, `AutonomyCeiling` | a predisposing condition of a scenario |
| 3 | `ApprovalPolicy`, `ToolGrant`, `Guardrail`, `EmergencyStop` | a control |
| 4 | `Incident`, `AnomalyAlert`, `RiskScenario` | a scenario or an event |
| 5 | `ModelProvider`, `Model` | a third-party or supply-chain dependency |

Connect by IRI in a separate module, with annotation links first (`skos:closeMatch`) and axioms only once the owner agrees.
