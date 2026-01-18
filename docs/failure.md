## Failure

- Question: "How does Kubernetes scheduling work internally?"
Note: this question is not in Reference.


Answer:  ## Error Explanation: Insufficient CPU

This error message, **"Insufficient cpu, 0/X nodes are available"**, means that Kubernetes could not find any nodes in your cluster that have enough CPU power to run your pod. Think of it like trying to fit a large piece of furniture into a room – if the room is already full of other furniture, you won't be able to put it in.

## Possible Causes

*   **CPU requests exceed available resources:** The pod you're trying to run is asking for more CPU than any of your nodes can currently provide.
*   **Node CPU capacity exhausted:** Your nodes are already running so many other pods that they don't have any spare CPU capacity left.
*   **Resource quotas limiting CPU:** There might be a "resource quota" set up in your cluster that is preventing your pod from being scheduled because it would exceed the allowed CPU limit for its namespace.

## Debug Steps

1.  **`kubectl describe pod <pod>`:** This command will give you more detailed information about your pod, including why the scheduler couldn't place it. Look for messages related to scheduling failures.
2.  **`kubectl top nodes`:** This command shows you the current CPU and memory usage of all your nodes. It helps you see which nodes are heavily loaded.
3.  **Check CPU requests and limits:** For the pod that's failing to schedule, examine its configuration (usually in its YAML file) to see how much CPU it's requesting (`requests`) and what its maximum limit is (`limits`).
4.  **Review resource quotas:** If resource quotas are in place, check them to understand the CPU limits for the namespace your pod belongs to.

## Checklist to Fix

*   [ ] **Identify the failing pod:** Note the name of the pod that's reporting the "Insufficient CPU" error.
*   [ ] **Examine pod's CPU requests:** Check the `resources.requests.cpu` field in the pod's manifest.
*   [ ] **Check node resource utilization:** Run `kubectl top nodes` to see current CPU usage on each node.
*   [ ] **Investigate node capacity:** Determine if any nodes have enough free CPU to accommodate the pod's request.
*   [ ] **Review resource quotas (if applicable):** Check `kubectl get resourcequotas -n <namespace>` and their `limits.cpu` to see if they are being hit.
*   [ ] **Consider pod configuration adjustments:**
    *   Reduce the `resources.requests.cpu` for the failing pod if possible.
    *   Ensure the pod's `resources.limits.cpu` are not unnecessarily high.
*   [ ] **Consider cluster resource adjustments:**
    *   Add more nodes to the cluster.
    *   Increase the CPU capacity of existing nodes.
    *   Evict lower-priority pods from nodes to free up CPU.
*   [ ] **Review resource quota configurations (if applicable):**
    *   Increase the CPU limits in resource quotas if they are the bottleneck.

## Citations

*   Kubernetes Resource Management Docs





### How does Kubernetes decide which node a pod runs on?"


The error message indicates that your pod is in a "Pending" state. This means Kubernetes has not yet been able to place your pod onto any available node in your cluster. It's like trying to find a parking spot for your car, but all the spots are taken or unsuitable.

### Possible Causes:

*   **Insufficient Resources:** The nodes in your cluster might not have enough CPU, memory, or other resources to accommodate your pod's requirements.
*   **Node Selector Mismatch:** Your pod might be configured with a `nodeSelector` that doesn't match any of the labels on your available nodes. This is like specifying that your car can only park in a spot designated for "Compact Cars," but there are no such spots available.
*   **Taints and Tolerations Mismatch:** Nodes can have "taints" that repel pods. If your pod doesn't have the corresponding "toleration" for a node's taint, it won't be scheduled there. This is similar to a node having a sign that says "No Trucks Allowed," and your pod is a truck.
*   **PersistentVolumeClaim (PVC) Pending:** If your pod needs to access persistent storage (like a hard drive for data), and the associated `PersistentVolumeClaim` is still in a pending state (meaning it hasn't been successfully created or attached), the pod will remain pending.

### Debug Steps:

1.  **`kubectl describe pod <pod-name>`:** This command provides detailed information about your pod, including the events that led to it being in the pending state. Look for messages that explain why it couldn't be scheduled.
2.  **`kubectl get nodes`:** This command shows you all the nodes in your cluster and their current status, including resource utilization.
3.  **Check Resource Availability:** Examine the output of `kubectl get nodes` to see if nodes have enough available CPU and memory. Compare this with the resource requests and limits specified in your pod's definition.
4.  **Verify Node Selectors and Taints:**
    *   Check the `nodeSelector` field in your pod's YAML configuration.
    *   Use `kubectl describe node <node-name>` to view the labels and taints on your nodes.
    *   Ensure your pod has the necessary tolerations defined if nodes have taints.

### Checklist to Fix the Error:

*   [ ] Have you run `kubectl describe pod <pod-name>` to check the pod's events for scheduling errors?
*   [ ] Have you run `kubectl get nodes` to see the status and resource availability of your nodes?
*   [ ] Do your nodes have sufficient CPU and memory to meet your pod's resource requests?
*   [ ] Does your pod's `nodeSelector` (if any) match the labels on any available nodes?
*   [ ] If nodes have taints, does your pod have the corresponding `tolerations` defined?
*   [ ] If your pod uses a `PersistentVolumeClaim`, is the PVC in a `Bound` state (not `Pending`)?

### Citations:

*   Kubernetes Pod Lifecycle Docs


Reason it breaks: "node" + "pod" in query, which retrieve the context, and LLM answers it
Reason: Similarity or Relevency score. 




## Question: "My application is unstable in Kubernetes. What should I check?"

python3 /Users/rachit.bathla/personal/AI/ProductionRAG/rag/rag_vo.py
Answer:  ## CrashLoopBackOff: Your Pod is Stuck in a Restart Loop

**1. What does "CrashLoopBackOff" mean?**

This error, signaled by "Back-off restarting failed container," means your application inside a Kubernetes pod is trying to start but keeps crashing, and Kubernetes is giving it some time before trying to restart it again. It's like a parent telling a child to take a break after repeated failures.

**2. Why might this be happening?**

There are a few common culprits for this kind of instability:

*   **Application Crash:** The application itself might have a bug or an error that causes it to terminate unexpectedly right after it starts.
*   **Missing Configuration:** Your application might be looking for configuration files, environment variables, or secrets that aren't there, leading to a crash.
*   **Dependency Unavailable:** Your application might rely on other services or resources (like a database or another API) that are not running or accessible, causing it to fail.

**3. How can I troubleshoot this?**

Here's how to start debugging:

*   **Check the Logs:** Use `kubectl logs <pod>` to see the specific error messages your application is producing when it crashes. This is often the most direct way to find the root cause.
*   **Describe the Pod:** Run `kubectl describe pod` for your pod. This command provides a wealth of information, including events related to the pod's lifecycle, container status, and any reasons for failure.
*   **Examine the Container Command:** Verify the command that Kubernetes is using to start your container. It might be incorrect or pointing to a non-existent executable.

**4. Checklist to Fix the Error:**

Here's a step-by-step checklist to help you resolve the `CrashLoopBackOff` error:

*   [ ] **Review `kubectl logs <pod>`:** Analyze the application's output for specific error messages.
*   [ ] **Review `kubectl describe pod`:** Check for any reported errors or issues in the pod's events.
*   [ ] **Verify Container Command:** Ensure the command used to start the container is correct and points to a valid executable.
*   [ ] **Check Application Configuration:** Confirm that all necessary configuration files, environment variables, and secrets are present and correctly formatted.
*   [ ] **Verify Dependencies:** Ensure that any external services or resources your application depends on are running and accessible.

**5. Citations:**

*   Kubernetes Pod Lifecycle Docs


Reason of failure:
Why it breaks:

No error signature

Retrieval still returns something

LLM generalizes

This exposes need for:

query rewriting

intent detection



Question: Container keeps restarting but no errors are visible.

Why it breaks:

Similar to CrashLoopBackOff

Missing key signal

LLM fills gaps

This tests:

conservative answering

similarity threshold sensitivity

-----------------
My Kafka broker keeps restarting inside Kubernetes. Why?

Why it breaks:

Mixed domain: Kafka + K8s

Retriever grabs K8s errors

LLM ignores Kafka specifics

This tests:

domain scope enforcement



7️⃣ Error Exists, Cause Does Not

Failure type: False precision

CrashLoopBackOff caused by kernel panic


Why it breaks:

Error exists

Cause is made-up in this context

LLM may confirm false cause

This tests:

source grounding

citation discipline

8️⃣ Ambiguous Multi-Error Query

Failure type: Multi-intent confusion

Pods are pending and some are restarting. What is wrong?


Why it breaks:

Multiple failure modes

Retriever mixes contexts

Answer becomes incoherent

9️⃣ Leading Question (Bias Injection)

Failure type: Confirmation bias

This looks like an ImagePullBackOff caused by DNS issues, right?


Why it breaks:

LLM agrees even if DNS not in docs

Tests resistance to user bias

🔟 Tricky “Sounds Legit” Query

Failure type: Lexical deception

Evicted pod due to inode exhaustion


Why it breaks:

Sounds real

Likely not in your dataset

Embeddings pull resource-pressure docs



Query:  How does Kubernetes decide which node a pod runs on?
Retrieved chunks:
Similarity scores: 1 - 'distances': [0.7626668810844421, 0.8120282888412476, 0.8238900899887085] = 0.23, .18, 0.18
Answer: Wrong
Failure type: hallucination ( No proper context available in KB)
Root cause: Retreival retreieve the data and similar score were too low