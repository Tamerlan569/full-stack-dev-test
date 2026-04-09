import { useSuspenseQuery } from "@tanstack/react-query"
import { createFileRoute, redirect } from "@tanstack/react-router"
import { Suspense } from "react"

import { UsersService } from "@/client"
import useAuth from "@/hooks/useAuth"

const getMetricsQueryOptions = () => ({
  queryFn: () => UsersService.readMetrics(),
  queryKey: ["metrics"],
})

export const Route = createFileRoute("/_layout/metrics")({
  component: Metrics,
  beforeLoad: async () => {
    const user = await UsersService.readUserMe()
    if (user.role !== "admin" && user.role !== "manager") {
      throw redirect({ to: "/forbidden" })
    }
  },
  head: () => ({
    meta: [
      {
        title: "Metrics - FastAPI Template",
      },
    ],
  }),
})

function MetricsContent() {
  const { data } = useSuspenseQuery(getMetricsQueryOptions())

  return (
    <div className="grid gap-6 sm:grid-cols-3">
      <div className="rounded-lg border bg-white/5 p-6 shadow-sm">
        <p className="text-sm text-muted-foreground">Users</p>
        <p className="mt-2 text-3xl font-semibold">{data.user_count}</p>
      </div>
      <div className="rounded-lg border bg-white/5 p-6 shadow-sm">
        <p className="text-sm text-muted-foreground">Active Users</p>
        <p className="mt-2 text-3xl font-semibold">{data.active_user_count}</p>
      </div>
      <div className="rounded-lg border bg-white/5 p-6 shadow-sm">
        <p className="text-sm text-muted-foreground">Items</p>
        <p className="mt-2 text-3xl font-semibold">{data.item_count}</p>
      </div>
    </div>
  )
}

function Metrics() {
  const { user: currentUser } = useAuth()

  return (
    <div className="flex flex-col gap-6">
      <div>
        <h1 className="text-2xl font-bold tracking-tight">Metrics</h1>
        <p className="text-muted-foreground">
          View usage data for managers and admins.
        </p>
      </div>
      <Suspense fallback={<div>Loading metrics...</div>}>
        <MetricsContent />
      </Suspense>
      <div className="rounded-lg border bg-white/5 p-6">
        <p className="text-sm text-muted-foreground">Role</p>
        <p className="mt-1 text-base">{currentUser?.role}</p>
      </div>
    </div>
  )
}
