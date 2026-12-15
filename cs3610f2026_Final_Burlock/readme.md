The pattern for this problem is Chain of Responsibility + Strategy.

Since a request is forwarded to the next tier of management until the appropriate level to handle the request is found, this indicates to me the Chain of Responsibility pattern. It follows the basic pattern of either processing the request itself or passing it up the chain to either be handled or passed again.

Strategy comes from the company wanting to support different evaluation algorithms without changing the approval hierarchy. So based on an employees tier and the reason for leave, there may be a different evaluation process. The key here is that they want different algorithms for evaluating WITHOUT changing the hierarchy.
